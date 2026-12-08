from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Iterable

import pandas as pd

DATASET_GROUPS = {
    "v-librasil-raw": ("v-librasil-raw", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE"),
    "minds-libras-raw": ("minds-libras-raw", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE"),
}
HMDB_WEAK_NEGATIVE_CLASSES = frozenset({
    "brush_hair", "cartwheel", "catch", "climb", "climb_stairs", "dive", "drink", "eat",
    "fall_floor", "golf", "hit", "jump", "kick_ball", "pour", "push", "ride_bike",
    "ride_horse", "run", "shoot_ball", "shoot_bow", "situp", "somersault",
    "swing_baseball", "throw", "walk",
})
AMBIGUOUS_HMDB_CLASSES = frozenset({
    "clap", "draw_sword", "dribble", "handstand", "handstand_pushups", "hug", "kick", "kiss",
    "laugh", "pick", "pullup", "punch", "pushup", "shake_hands", "shoot_gun", "sit", "smile",
    "smoke", "sword", "sword_exercise", "talk", "turn", "wave",
})
INVENTORY_SCHEMA_VERSION = "1.0"
SPLIT_SEED = "signing-activity-grouped-split-v1"
HMDB_REPOSITORY = "Serrelab/hmdb51"
HMDB_REVISION = "1f1e6df3fccdfe34a230e60c00a799b82905b35f"
HMDB_ARCHIVE_NAME = "hmdb51_org.rar"
HMDB_ARCHIVE_SIZE = 2_124_008_126
HMDB_ARCHIVE_SHA256 = "9e714a0d8b76104d76e932764a7ca636f929fff66279cda3f2e326fa912a328e"
HMDB_ARCHIVE_LICENSE = "CC-BY-4.0"
HMDB_SELECTION_VERSION = "hmdb51-weak-action-map-v1"


def sha256_file(path: Path, chunk_size: int = 8 * 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_hmdb_acquisition(app_root: Path) -> dict:
    """Verify the already-authorized HMDB51 archive offline; never downloads or rewrites it."""
    raw_dir = app_root / "data" / "raw" / "hmdb51-raw"
    archive_path = raw_dir / HMDB_ARCHIVE_NAME
    manifest_path = raw_dir / "acquisition.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected = {
        "repository": HMDB_REPOSITORY,
        "revision": HMDB_REVISION,
        "file": HMDB_ARCHIVE_NAME,
        "license": HMDB_ARCHIVE_LICENSE,
        "size_bytes": HMDB_ARCHIVE_SIZE,
        "sha256": HMDB_ARCHIVE_SHA256,
        "gated": False,
        "cost_or_additional_terms": False,
        "status": "VERIFIED",
    }
    mismatches = {key: {"expected": value, "actual": manifest.get(key)} for key, value in expected.items() if manifest.get(key) != value}
    if mismatches:
        raise ValueError(f"Manifesto HMDB51 incompatível com a aquisição autorizada: {mismatches}")
    if not archive_path.is_file():
        raise FileNotFoundError(archive_path)
    actual_size = archive_path.stat().st_size
    if actual_size != HMDB_ARCHIVE_SIZE:
        raise ValueError(f"Tamanho HMDB51 inesperado: {actual_size}")
    actual_sha = sha256_file(archive_path)
    if actual_sha != HMDB_ARCHIVE_SHA256:
        raise ValueError(f"SHA-256 HMDB51 inesperado: {actual_sha}")
    return {**manifest, "verified_archive_path": str(archive_path), "verification_mode": "OFFLINE_SHA256_AND_SIZE"}


def _partition_groups(groups: Iterable[str]) -> dict[str, str]:
    """Assign whole groups deterministically and ensure each source has held-out groups."""
    ordered = sorted(set(groups), key=lambda value: hashlib.sha256(f"{SPLIT_SEED}:{value}".encode()).hexdigest())
    if len(ordered) < 3:
        return {group: "train" for group in ordered}
    test_count = max(1, round(len(ordered) * 0.15))
    validation_count = max(1, round(len(ordered) * 0.15))
    if test_count + validation_count >= len(ordered):
        test_count = validation_count = 1
    test = set(ordered[:test_count])
    validation = set(ordered[test_count:test_count + validation_count])
    return {group: "test" if group in test else "validation" if group in validation else "train" for group in ordered}
def _hmdb_source_group(path: Path, class_name: str) -> str:
    stem = path.stem.lower()
    marker = f"_{class_name.lower()}_u_"
    index = stem.rfind(marker)
    if index >= 0:
        return f"hmdb-source:{stem[:index]}"
    return f"hmdb-clip:{stem}"


def _hmdb_supervision(class_name: str) -> dict:
    role = "WEAK_NEGATIVE_CANDIDATE" if class_name in HMDB_WEAK_NEGATIVE_CLASSES and class_name not in AMBIGUOUS_HMDB_CLASSES else "UNLABELED_ACTION_SOURCE"
    return {
        "supervision_role": role,
        "evidence_reliability": "WEAK_NEGATIVE_CANDIDATE" if role == "WEAK_NEGATIVE_CANDIDATE" else "UNKNOWN_OR_AMBIGUOUS",
        "review_status": "NOT_REVIEWED",
        "specialist_reference": False,
    }


def _exclude_duplicate_conflicts(records: list[dict]) -> None:
    by_digest: dict[str, list[dict]] = {}
    for row in records:
        if row.get("sha256"):
            by_digest.setdefault(row["sha256"], []).append(row)
    for rows in by_digest.values():
        if len(rows) < 2:
            continue
        partitions = {row["partition"] for row in rows}
        labels = {(row["source_dataset"], row["source_label"], row["supervision_role"]) for row in rows}
        if len(partitions) > 1 or len(labels) > 1:
            for row in rows:
                row["split_status"] = "EXCLUDED_DUPLICATE_CONFLICT"
                row["exclusion_reason"] = "EXACT_DUPLICATE_CROSSES_PARTITIONS_OR_LABELS"
        else:
            ordered = sorted(rows, key=lambda row: (row["source_dataset"], row["source_id"]))
            for row in ordered[1:]:
                row["split_status"] = "EXCLUDED_EXACT_DUPLICATE"
                row["exclusion_reason"] = "DUPLICATE_OF_" + ordered[0]["source_dataset"] + ":" + ordered[0]["source_id"]


def _find_vlibrasil_annotations(raw_root: Path) -> Path:
    candidate = raw_root / "v-librasil-raw" / "annotations.csv"
    if candidate.is_file():
        return candidate
    candidate = raw_root / "v-librasil-raw" / "metadata" / "annotations.csv"
    if candidate.is_file():
        return candidate
    raise FileNotFoundError("V-LIBRASIL annotations.csv não encontrado")


def build_source_inventory(app_root: Path, *, hash_files: bool = True, fingerprint_inventory: Path | None = None) -> tuple[pd.DataFrame, dict]:
    """Inventory existing source clips and extracted HMDB clips without editing raw inputs."""
    raw_root = app_root / "data" / "raw"
    records: list[dict] = []
    fingerprints = {}
    if fingerprint_inventory is not None:
        old_inventory = pd.read_csv(fingerprint_inventory, dtype={"source_dataset": str, "source_id": str})
        fingerprints = {
            (row.source_dataset, row.source_id): (row.sha256, row.size_bytes)
            for row in old_inventory.itertuples()
            if isinstance(row.sha256, str) and row.sha256
        }
    provenance: dict[str, dict] = {}

    minds_root = raw_root / "minds-libras-raw"
    minds_annotations = pd.read_csv(minds_root / "annotations.csv", dtype=str)
    if len(minds_annotations) != 800 or minds_annotations.video_id.duplicated().any():
        raise ValueError("Manifesto MINDS inesperado; não inventaria amostras divergentes")
    minds_manifest = app_root / "data" / "manifests" / "minds-libras-raw.json"
    provenance["minds-libras-raw"] = {
        "manifest_sha256": sha256_file(minds_manifest),
        "annotations_sha256": sha256_file(minds_root / "annotations.csv"),
        "revision": json.loads(minds_manifest.read_text(encoding="utf-8")).get("commit"),
    }
    for row in minds_annotations.to_dict("records"):
        path = minds_root / "videos" / row["video_id"]
        records.append({
            "source_dataset": "minds-libras-raw", "source_id": row["video_id"], "path": str(path),
            "source_label": row["class"], "source_label_kind": "isolated_vocabulary_item",
            "signer_id": f"minds:{row['user_id']}", "source_group": f"minds:{row['user_id']}",
            "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
            "review_status": "NOT_REVIEWED", "specialist_reference": False,
        })

    v_root = raw_root / "v-librasil-raw"
    v_annotations_path = _find_vlibrasil_annotations(raw_root)
    v_annotations = pd.read_csv(v_annotations_path, dtype=str)
    if len(v_annotations) != 4086 or v_annotations.video_name.duplicated().any():
        raise ValueError("Manifesto V-LIBRASIL inesperado; não inventaria amostras divergentes")
    v_manifest = app_root / "data" / "manifests" / "v-librasil-raw.json"
    provenance["v-librasil-raw"] = {
        "manifest_sha256": sha256_file(v_manifest),
        "annotations_sha256": sha256_file(v_annotations_path),
        "revision": json.loads(v_manifest.read_text(encoding="utf-8")).get("commit"),
    }
    for row in v_annotations.to_dict("records"):
        path = v_root / "videos" / row["video_name"]
        records.append({
            "source_dataset": "v-librasil-raw", "source_id": row["video_id"], "path": str(path),
            "source_label": row["class"], "source_label_kind": "isolated_vocabulary_item",
            "signer_id": f"vlibrasil:{row['user_id']}", "source_group": f"vlibrasil:{row['user_id']}",
            "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
            "review_status": "NOT_REVIEWED", "specialist_reference": False,
        })

    hmdb_root = raw_root / "hmdb51-raw" / "extracted"
    if not hmdb_root.is_dir():
        raise FileNotFoundError(f"HMDB51 extraído não encontrado: {hmdb_root}")
    acquisition = verify_hmdb_acquisition(app_root)
    extraction_path = app_root / "data" / "processed" / "signing-activity" / "hmdb51_extraction_inventory.json"
    extraction = json.loads(extraction_path.read_text(encoding="utf-8"))
    for class_dir in sorted(path for path in hmdb_root.iterdir() if path.is_dir()):
        class_name = class_dir.name.lower()
        if class_name not in {item["class"] for item in extraction["classes"]}:
            raise ValueError(f"Classe HMDB ausente do manifesto de extração: {class_name}")
        for path in sorted(path for path in class_dir.iterdir() if path.is_file()):
            records.append({
                "source_dataset": "HMDB51", "source_id": f"{class_name}/{path.name}", "path": str(path),
                "source_label": class_name, "source_label_kind": "HMDB51_ORIGINAL_ACTION_LABEL",
                "signer_id": "UNKNOWN", "source_group": _hmdb_source_group(path, class_name),
                **_hmdb_supervision(class_name),
            })

    missing = []
    digests: dict[str, list[str]] = {}
    for row in records:
        path = Path(row["path"])
        if not path.is_file():
            missing.append(str(path))
            row["file_status"] = "MISSING"
            row["size_bytes"] = None
            row["sha256"] = None
        else:
            row["file_status"] = "PRESENT"
            row["size_bytes"] = path.stat().st_size
            previous = fingerprints.get((row["source_dataset"], row["source_id"]))
            row["sha256"] = previous[0] if previous and int(previous[1]) == row["size_bytes"] else sha256_file(path) if hash_files else None
            if row["sha256"]:
                digests.setdefault(row["sha256"], []).append(row["source_id"])

    duplicates = {digest: ids for digest, ids in digests.items() if len(ids) > 1}
    for row in records:
        duplicate_sources = digests.get(row["sha256"], []) if row["sha256"] else []
        row["duplicate_group"] = hashlib.sha256("|".join(sorted(duplicate_sources or [row["source_id"]])).encode()).hexdigest()
        row["split_group"] = f"{row['source_dataset']}:{row['source_group']}"

    source_groups: dict[str, set[str]] = {}
    for row in records:
        source_groups.setdefault(row["source_dataset"], set()).add(row["split_group"])
    group_partitions: dict[str, str] = {}
    for groups in source_groups.values():
        group_partitions.update(_partition_groups(groups))
    for row in records:
        row["partition"] = group_partitions[row["split_group"]]
        row["source_archive_sha256"] = acquisition["sha256"] if row["source_dataset"] == "HMDB51" else None
        row["split_status"] = "INCLUDED" if row["file_status"] == "PRESENT" else "EXCLUDED_MISSING_FILE"
        row["exclusion_reason"] = None if row["file_status"] == "PRESENT" else "SOURCE_FILE_MISSING"

    # Keep signer/source groups intact; exclude exact duplicates if they cross partitions.
    _exclude_duplicate_conflicts(records)

    included = [row for row in records if row["split_status"] == "INCLUDED"]
    split_groups = {name: {row["split_group"] for row in included if row["partition"] == name} for name in ("train", "validation", "test")}
    if (split_groups["train"] & split_groups["validation"]) or (split_groups["train"] & split_groups["test"]) or (split_groups["validation"] & split_groups["test"]):
        raise AssertionError("Sinalizador/origem atravessou partições")
    included_duplicate_splits: dict[str, set[str]] = {}
    for row in included:
        if row["sha256"]:
            included_duplicate_splits.setdefault(row["sha256"], set()).add(row["partition"])
    if any(len(partitions) > 1 for partitions in included_duplicate_splits.values()):
        raise AssertionError("Duplicata exata atravessou partições")
    frame = pd.DataFrame.from_records(records)
    metadata = {
        "schema_version": INVENTORY_SCHEMA_VERSION,
        "split_seed": SPLIT_SEED,
        "split_policy": "Sort groups by SHA256(seed:group); assign rounded 15% of groups to test and next rounded 15% to validation; remaining groups to train. Exact cross-partition or cross-label duplicates are excluded.",
        "hmdb_selection_version": HMDB_SELECTION_VERSION,
        "provenance": provenance,
        "hmdb51": {
            "archive_sha256": acquisition["sha256"], "archive_revision": acquisition["revision"],
            "published_clip_count": extraction["published_video_count_claim"],
            "extracted_clip_count": extraction["video_file_count"],
            "count_difference": extraction["video_count_difference_vs_published_claim"],
            "source_discrepancy_note": "83 clips below published corpus count; unavailable clip identifiers are not inferred.",
        },
        "inventory_rows": len(frame),
        "missing_video_count": int((frame.file_status == "MISSING").sum()),
        "missing_video_examples": missing[:25],
        "sha256_computed": all(row["sha256"] is not None for row in records if row["file_status"] == "PRESENT"),
        "fingerprints_reused_from": str(fingerprint_inventory) if fingerprint_inventory else None,
        "exact_duplicate_groups": len(duplicates),
        "included_rows": int(frame.split_status.eq("INCLUDED").sum()),
        "split_counts_included": frame[frame.split_status.eq("INCLUDED")].partition.value_counts().sort_index().to_dict(),
        "split_counts_all_records": frame.partition.value_counts().sort_index().to_dict(),
        "exclusion_reason_counts": frame.exclusion_reason.fillna("NONE").value_counts().sort_index().to_dict(),
        "role_counts": frame.supervision_role.value_counts().sort_index().to_dict(),
        "specialist_reference_count": int(frame.specialist_reference.sum()),
        "researcher_reviewed_count": int((frame.review_status == "RESEARCHER_REVIEWED").sum()),
    }
    return frame, metadata


def save_inventory(frame: pd.DataFrame, metadata: dict, output_dir: Path, run_id: str) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "inventory": output_dir / f"source-inventory-{run_id}.csv",
        "splits": output_dir / f"partitions-{run_id}.csv",
        "metadata": output_dir / f"inventory-metadata-{run_id}.json",
    }
    for path in outputs.values():
        if path.exists():
            raise FileExistsError(path)
    frame.to_csv(outputs["inventory"], index=False)
    frame[["source_dataset", "source_id", "sha256", "duplicate_group", "split_group", "partition", "split_status", "exclusion_reason", "supervision_role", "evidence_reliability"]].to_csv(outputs["splits"], index=False)
    outputs["metadata"].write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return outputs
