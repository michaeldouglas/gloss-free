"""Read-only inventory checks for experimental Libras content identification.

This module reads existing manifests and frozen feature-011 inventory rows. It
does not decode, copy, relabel, or modify source videos.
"""

from __future__ import annotations

import csv
import hashlib
import json
import argparse
import re
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


INVENTORY_SCHEMA = "libras-content-source-inventory.v1"
REQUIRED_INVENTORY_COLUMNS = {
    "source_dataset",
    "source_id",
    "path",
    "source_label",
    "source_label_kind",
    "source_group",
    "supervision_role",
    "evidence_reliability",
    "review_status",
    "file_status",
    "size_bytes",
    "sha256",
    "duplicate_group",
    "split_group",
    "partition",
    "split_status",
    "exclusion_reason",
}


@dataclass(frozen=True)
class ManifestSummary:
    manifest_path: str
    manifest_sha256: str
    repo_id: str
    revision: str
    acquired_at_utc: str
    license_statement: str
    declared_files: int
    declared_video_files: int
    statuses: dict[str, int]
    locally_present: int
    locally_missing: int
    local_size_mismatches: int


@dataclass(frozen=True)
class AcquisitionSummary:
    manifest_path: str
    manifest_sha256: str
    repository: str
    revision: str
    file: str
    license: str
    size_bytes: int | None
    sha256: str
    status: str
    gated: bool | None
    cost_or_additional_terms: bool | None
    locally_present: bool
    local_size_bytes: int | None


@dataclass(frozen=True)
class FrozenInventorySummary:
    inventory_path: str
    inventory_sha256: str
    records: int
    source_datasets: dict[str, int]
    source_labels: dict[str, int]
    file_status: dict[str, int]
    supervision_roles: dict[str, int]
    evidence_reliability: dict[str, int]
    review_status: dict[str, int]
    partitions: dict[str, int]
    split_status: dict[str, int]
    current_path_status: dict[str, int]
    current_path_size_mismatches: int
    split_groups: int
    missing_split_groups: int
    missing_hashes: int
    invalid_hashes: int
    duplicate_hash_groups: int
    cross_partition_duplicate_hash_groups: int
    cross_partition_included_duplicate_hash_groups: int
    duplicate_hash_details: list[dict]
    reliability_role_mismatches: int
    excluded_records: int
    schema_missing_columns: list[str]


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _counts(values: Iterable[str]) -> dict[str, int]:
    return dict(sorted(Counter(value or "UNKNOWN" for value in values).items()))


def summarize_manifest(path: Path) -> ManifestSummary:
    """Summarize the acquisition manifest without checking or opening media."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    files = payload.get("files")
    if not isinstance(files, dict):
        raise ValueError(f"Manifesto sem objeto files: {path}")
    statuses = Counter(
        str(entry.get("status") or "UNKNOWN")
        for entry in files.values()
        if isinstance(entry, dict)
    )
    video_files = sum(
        1 for name in files if Path(name).suffix.casefold() in {".mp4", ".avi", ".mkv", ".mov"}
    )
    local_present = 0
    local_missing = 0
    local_size_mismatches = 0
    for entry in files.values():
        if not isinstance(entry, dict) or not entry.get("local_path"):
            continue
        local_path = Path(str(entry["local_path"]))
        try:
            stat = local_path.stat()
        except OSError:
            local_missing += 1
            continue
        local_present += 1
        expected_size = entry.get("expected_size_bytes")
        if expected_size is not None and stat.st_size != int(expected_size):
            local_size_mismatches += 1
    return ManifestSummary(
        manifest_path=str(path),
        manifest_sha256=_sha256(path),
        repo_id=str(payload.get("repo_id") or "UNKNOWN"),
        revision=str(payload.get("commit") or "UNKNOWN"),
        acquired_at_utc=str(payload.get("acquired_at_utc") or "UNKNOWN"),
        license_statement=str(payload.get("license") or payload.get("license_statement") or "NOT_RECORDED_IN_ACQUISITION_MANIFEST"),
        declared_files=len(files),
        declared_video_files=video_files,
        statuses=dict(sorted(statuses.items())),
        locally_present=local_present,
        locally_missing=local_missing,
        local_size_mismatches=local_size_mismatches,
    )


def summarize_acquisition_manifest(path: Path) -> AcquisitionSummary:
    """Read one archive acquisition record and inspect local file metadata only."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    archive = path.parent / str(payload.get("file") or "")
    try:
        stat = archive.stat()
    except OSError:
        stat = None
    return AcquisitionSummary(
        manifest_path=str(path),
        manifest_sha256=_sha256(path),
        repository=str(payload.get("repository") or "UNKNOWN"),
        revision=str(payload.get("revision") or "UNKNOWN"),
        file=str(payload.get("file") or "UNKNOWN"),
        license=str(payload.get("license") or "UNKNOWN"),
        size_bytes=payload.get("size_bytes"),
        sha256=str(payload.get("sha256") or "UNKNOWN"),
        status=str(payload.get("status") or "UNKNOWN"),
        gated=payload.get("gated"),
        cost_or_additional_terms=payload.get("cost_or_additional_terms"),
        locally_present=stat is not None,
        local_size_bytes=stat.st_size if stat is not None else None,
    )


def summarize_frozen_inventory(path: Path) -> FrozenInventorySummary:
    """Summarize the canonical feature-011 CSV, preserving every source field."""
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = set(reader.fieldnames or [])
        missing_columns = sorted(REQUIRED_INVENTORY_COLUMNS - columns)
        rows = list(reader)

    hashes = Counter(row.get("sha256", "").strip().casefold() for row in rows)
    duplicate_hash_groups = sum(1 for digest, count in hashes.items() if digest and count > 1)
    duplicate_details: list[dict] = []
    for digest, count in sorted(hashes.items()):
        if not digest or count < 2:
            continue
        matching = [row for row in rows if row.get("sha256", "").strip().casefold() == digest]
        duplicate_details.append({
            "sha256": digest,
            "records": count,
            "source_datasets": _counts(row.get("source_dataset", "") for row in matching),
            "partitions": _counts(row.get("partition", "") for row in matching),
            "split_groups": sorted({row.get("split_group", "").strip() or "UNKNOWN" for row in matching}),
            "split_status": _counts(row.get("split_status", "") for row in matching),
            "included_records": sum(row.get("split_status", "").strip().upper() == "INCLUDED" for row in matching),
            "included_partitions": sorted({
                row.get("partition", "").strip() for row in matching
                if row.get("split_status", "").strip().upper() == "INCLUDED"
            }),
            "cross_partition": len({row.get("partition", "").strip() for row in matching}) > 1,
        })
    groups = {row.get("split_group", "").strip() for row in rows}
    groups.discard("")
    expected_reliability = {
        "PRELIMINARY_POSITIVE": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
        "WEAK_NEGATIVE_CANDIDATE": "WEAK_NEGATIVE_CANDIDATE",
        "UNLABELED_ACTION_SOURCE": "UNKNOWN_OR_AMBIGUOUS",
    }
    reliability_role_mismatches = sum(
        row.get("evidence_reliability", "").strip()
        != expected_reliability.get(row.get("supervision_role", "").strip(), row.get("evidence_reliability", "").strip())
        for row in rows
    )
    valid_hash = re.compile(r"^[0-9a-fA-F]{64}$")
    current_path_status: Counter[str] = Counter()
    current_path_size_mismatches = 0
    for row in rows:
        value = row.get("path", "").strip()
        if not value:
            current_path_status["UNKNOWN_PATH"] += 1
            continue
        try:
            stat = Path(value).stat()
        except OSError:
            current_path_status["MISSING"] += 1
            continue
        current_path_status["PRESENT"] += 1
        declared_size = row.get("size_bytes", "").strip()
        if declared_size:
            try:
                if stat.st_size != int(float(declared_size)):
                    current_path_size_mismatches += 1
            except ValueError:
                current_path_size_mismatches += 1
    return FrozenInventorySummary(
        inventory_path=str(path),
        inventory_sha256=_sha256(path),
        records=len(rows),
        source_datasets=_counts(row.get("source_dataset", "") for row in rows),
        source_labels=_counts(row.get("source_label", "") for row in rows),
        file_status=_counts(row.get("file_status", "") for row in rows),
        supervision_roles=_counts(row.get("supervision_role", "") for row in rows),
        evidence_reliability=_counts(row.get("evidence_reliability", "") for row in rows),
        review_status=_counts(row.get("review_status", "") for row in rows),
        partitions=_counts(row.get("partition", "") for row in rows),
        split_status=_counts(row.get("split_status", "") for row in rows),
        current_path_status=dict(sorted(current_path_status.items())),
        current_path_size_mismatches=current_path_size_mismatches,
        split_groups=len(groups),
        missing_split_groups=sum(not row.get("split_group", "").strip() for row in rows),
        missing_hashes=sum(not row.get("sha256", "").strip() for row in rows),
        invalid_hashes=sum(
            bool(row.get("sha256", "").strip()) and not valid_hash.fullmatch(row.get("sha256", "").strip())
            for row in rows
        ),
        duplicate_hash_groups=duplicate_hash_groups,
        cross_partition_duplicate_hash_groups=sum(bool(item["cross_partition"]) for item in duplicate_details),
        cross_partition_included_duplicate_hash_groups=sum(
            len(item["included_partitions"]) > 1
            for item in duplicate_details
        ),
        duplicate_hash_details=duplicate_details,
        reliability_role_mismatches=reliability_role_mismatches,
        excluded_records=sum(
            bool(row.get("exclusion_reason", "").strip())
            or row.get("split_status", "").strip().upper() != "INCLUDED"
            for row in rows
        ),
        schema_missing_columns=missing_columns,
    )


def validate_frozen_inventory(path: Path) -> dict:
    """Return row-level metadata findings; never interpret them as video labels."""
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = set(reader.fieldnames or [])
        rows = list(reader)
    findings: list[dict] = []
    for index, row in enumerate(rows, start=2):
        source_id = row.get("source_id", "").strip() or "UNKNOWN"
        missing = sorted(
            name for name in ("source_dataset", "source_id", "source_label", "supervision_role", "evidence_reliability", "split_group", "partition")
            if not row.get(name, "").strip()
        )
        if missing:
            findings.append({"row": index, "source_id": source_id, "issue": "MISSING_REQUIRED_VALUE", "fields": missing})
        digest = row.get("sha256", "").strip()
        if not digest or not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
            findings.append({"row": index, "source_id": source_id, "issue": "MISSING_OR_INVALID_SHA256"})
        media_path = row.get("path", "").strip()
        if media_path:
            try:
                stat = Path(media_path).stat()
            except OSError:
                findings.append({"row": index, "source_id": source_id, "issue": "CURRENT_SOURCE_FILE_MISSING"})
            else:
                declared_size = row.get("size_bytes", "").strip()
                if declared_size:
                    try:
                        size_matches = stat.st_size == int(float(declared_size))
                    except ValueError:
                        size_matches = False
                    if not size_matches:
                        findings.append({"row": index, "source_id": source_id, "issue": "SOURCE_FILE_SIZE_MISMATCH"})
        if row.get("split_status", "").strip().upper() != "INCLUDED" and not row.get("exclusion_reason", "").strip():
            findings.append({"row": index, "source_id": source_id, "issue": "EXCLUSION_WITHOUT_REASON"})
        if row.get("review_status", "").strip().upper() == "SPECIALIST_REVIEWED" and row.get("specialist_reference", "").strip().casefold() not in {"true", "1", "yes"}:
            findings.append({"row": index, "source_id": source_id, "issue": "SPECIALIST_STATUS_WITHOUT_REFERENCE"})
    summary = asdict(summarize_frozen_inventory(path))
    duplicate_leakage = [
        item for item in summary["duplicate_hash_details"]
        if item["cross_partition"] and item["included_records"] > 0
    ]
    return {
        "schema_missing_columns": sorted(REQUIRED_INVENTORY_COLUMNS - columns),
        "summary": summary,
        "cross_partition_included_duplicate_hash_groups": duplicate_leakage,
        "findings": findings,
    }


def split_group_key(row: dict[str, str]) -> tuple[str, str]:
    """Return a conservative group key without guessing an unknown signer."""
    for field in ("split_group", "source_group"):
        value = row.get(field, "").strip()
        if value:
            return value, field
    signer = row.get("signer_id", "").strip()
    if signer:
        return f"{row.get('source_dataset', 'UNKNOWN').strip()}:{signer}", "signer_id"
    dataset = row.get("source_dataset", "UNKNOWN").strip() or "UNKNOWN"
    return f"UNKNOWN_SOURCE_GROUP:{dataset}", "UNKNOWN_SOURCE_GROUP_FALLBACK"


def prepare_content_training_inventory(path: Path) -> tuple[list[dict[str, str]], dict]:
    """Select weak-label training candidates, reusing frozen partitions only."""
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    target_by_role = {
        "PRELIMINARY_POSITIVE": "LIBRAS_SIGN_EXAMPLE_PRELIMINARY",
        "WEAK_NEGATIVE_CANDIDATE": "HMDB51_HUMAN_ACTION_WEAK_NEGATIVE_CANDIDATE",
    }
    exclusions: Counter[str] = Counter()
    selected: list[dict[str, str]] = []
    for row in rows:
        role = row.get("supervision_role", "").strip()
        if role not in target_by_role:
            exclusions["UNLABELED_SOURCE_ROLE"] += 1
            continue
        if row.get("split_status", "").strip().upper() != "INCLUDED":
            exclusions[row.get("split_status", "EXCLUDED_UNSPECIFIED").strip().upper()] += 1
            continue
        if row.get("file_status", "").strip().upper() != "PRESENT":
            exclusions["SOURCE_FILE_NOT_PRESENT_IN_FROZEN_INVENTORY"] += 1
            continue
        digest = row.get("sha256", "").strip()
        if not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
            exclusions["MISSING_OR_INVALID_SHA256"] += 1
            continue
        media_path = row.get("path", "").strip()
        try:
            stat = Path(media_path).stat()
        except OSError:
            exclusions["CURRENT_SOURCE_FILE_MISSING"] += 1
            continue
        declared_size = row.get("size_bytes", "").strip()
        if declared_size:
            try:
                if stat.st_size != int(float(declared_size)):
                    exclusions["CURRENT_SOURCE_SIZE_MISMATCH"] += 1
                    continue
            except ValueError:
                exclusions["INVALID_DECLARED_SIZE"] += 1
                continue
        partition = row.get("partition", "").strip().lower()
        if partition not in {"train", "validation", "test"}:
            exclusions["INVALID_OR_MISSING_FROZEN_PARTITION"] += 1
            continue
        group, group_basis = split_group_key(row)
        prepared = dict(row)
        prepared["target_label"] = target_by_role[role]
        prepared["target_label_reliability"] = row.get("evidence_reliability", "UNKNOWN")
        prepared["split_group_key"] = group
        prepared["split_group_basis"] = group_basis
        selected.append(prepared)

    by_group: dict[str, list[dict[str, str]]] = {}
    by_hash: dict[str, list[dict[str, str]]] = {}
    for row in selected:
        by_group.setdefault(row["split_group_key"], []).append(row)
        by_hash.setdefault(row["sha256"].casefold(), []).append(row)
    rejected_ids: set[tuple[str, str]] = set()
    for group_rows in by_group.values():
        if len({row["partition"].strip().lower() for row in group_rows}) > 1:
            exclusions["SPLIT_GROUP_CROSSES_FROZEN_PARTITIONS"] += len(group_rows)
            rejected_ids.update((row["source_dataset"], row["source_id"]) for row in group_rows)
    for hash_rows in by_hash.values():
        if len(hash_rows) < 2:
            continue
        labels = {row["target_label"] for row in hash_rows}
        partitions = {row["partition"].strip().lower() for row in hash_rows}
        if len(labels) > 1 or len(partitions) > 1:
            reason = "CONFLICTING_DUPLICATE_HASH" if len(labels) > 1 else "CROSS_PARTITION_DUPLICATE_HASH"
            exclusions[reason] += len(hash_rows)
            rejected_ids.update((row["source_dataset"], row["source_id"]) for row in hash_rows)
        else:
            canonical = min(hash_rows, key=lambda row: (row["source_dataset"], row["source_id"]))
            for duplicate in hash_rows:
                if duplicate is canonical:
                    continue
                exclusions["EXACT_DUPLICATE_HASH"] += 1
                rejected_ids.add((duplicate["source_dataset"], duplicate["source_id"]))
    eligible = [
        row for row in selected
        if (row["source_dataset"], row["source_id"]) not in rejected_ids
    ]
    eligible_groups: dict[str, set[str]] = {}
    source_groups: dict[str, set[str]] = {}
    target_groups: dict[str, set[str]] = {}
    for row in eligible:
        eligible_groups.setdefault(row["split_group_key"], set()).add(row["partition"].strip().lower())
        source_groups.setdefault(row["source_dataset"], set()).add(row["split_group_key"])
        target_groups.setdefault(row["target_label"], set()).add(row["split_group_key"])
    if any(len(partitions) > 1 for partitions in eligible_groups.values()):
        raise ValueError("split_group elegível atravessa partições congeladas")
    return eligible, {
        "schema_version": "libras-content-training-inventory.v1",
        "source_inventory_path": str(path),
        "source_inventory_sha256": _sha256(path),
        "partition_policy": "REUSE_FEATURE_011_FROZEN_PARTITIONS_NO_NEW_RANDOM_SPLIT",
        "selected_before_duplicate_audit": len(selected),
        "eligible_records": len(eligible),
        "eligible_by_source": _counts(row["source_dataset"] for row in eligible),
        "eligible_by_target_label": _counts(row["target_label"] for row in eligible),
        "eligible_by_partition": _counts(row["partition"] for row in eligible),
        "eligible_by_source_and_partition": _counts(
            f"{row['source_dataset']}|{row['partition']}" for row in eligible
        ),
        "eligible_by_target_and_partition": _counts(
            f"{row['target_label']}|{row['partition']}" for row in eligible
        ),
        "eligible_split_groups": len(eligible_groups),
        "eligible_groups_by_source": {key: len(value) for key, value in sorted(source_groups.items())},
        "eligible_groups_by_target_label": {key: len(value) for key, value in sorted(target_groups.items())},
        "test_weak_label_denominators": {
            "preliminary_positive_candidates": sum(
                row["partition"].strip().lower() == "test" and row["target_label"] == "LIBRAS_SIGN_EXAMPLE_PRELIMINARY"
                for row in eligible
            ),
            "hmdb_weak_negative_candidates": sum(
                row["partition"].strip().lower() == "test" and row["target_label"] == "HMDB51_HUMAN_ACTION_WEAK_NEGATIVE_CANDIDATE"
                for row in eligible
            ),
            "expert_reference_denominators": "NOT_AVAILABLE",
        },
        "source_target_alignment": {
            source: _counts(row["target_label"] for row in eligible if row["source_dataset"] == source)
            for source in sorted({row["source_dataset"] for row in eligible})
        },
        "source_confounding_status": "PRESENT_IN_SOURCE_LABELS: Libras positive targets come from V-LIBRASIL/MINDS-Libras and weak negative targets come from HMDB51; held-out groups do not provide held-out dataset-source validation.",
        "exclusions": dict(sorted(exclusions.items())),
        "interpretation_limits": [
            "LIBRAS_SIGN_EXAMPLE_PRELIMINARY is an isolated sign-task source label, not a specialist language reference.",
            "HMDB51_HUMAN_ACTION_WEAK_NEGATIVE_CANDIDATE is not a verified non-sign label.",
            "The inventory reuses frozen feature-011 partitions and does not create new splits.",
            "This inventory does not decode or modify video content and is not model performance evidence.",
        ],
    }


def audit_temporal_cache_coverage(training_inventory: Path, cache_root: Path) -> dict:
    """Match existing temporal cache provenance to prepared records; do not extract video."""
    with training_inventory.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expected = {
        (row["source_dataset"], row["source_id"], row["sha256"].casefold(), row["partition"]): row
        for row in rows
    }
    seen: dict[tuple[str, str, str, str], str] = {}
    status_by_source: Counter[str] = Counter()
    status_by_target: Counter[str] = Counter()
    status_by_partition: Counter[str] = Counter()
    invalid: list[dict] = []
    for cache_path in cache_root.glob("*.json"):
        try:
            payload = json.loads(cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            invalid.append({"cache": cache_path.name, "issue": type(exc).__name__})
            continue
        provenance = payload.get("provenance") or {}
        key = (
            str(provenance.get("source_dataset", "")),
            str(provenance.get("source_id", "")),
            str(provenance.get("parent_sha256", "")).casefold(),
            str(provenance.get("partition", "")),
        )
        if key in seen:
            invalid.append({"cache": cache_path.name, "issue": "DUPLICATE_CACHE_IDENTITY"})
            continue
        if payload.get("feature_schema_version") != "temporal-landmark-flow-v1":
            invalid.append({"cache": cache_path.name, "issue": "UNSUPPORTED_FEATURE_SCHEMA"})
            continue
        seen[key] = str(payload.get("extraction_status", "UNKNOWN"))
    covered = expected.keys() & seen.keys()
    missing = expected.keys() - seen.keys()
    extra = seen.keys() - expected.keys()
    successful = 0
    for key, row in expected.items():
        status = seen.get(key, "CACHE_MISSING")
        status_by_source[f"{row['source_dataset']}|{status}"] += 1
        status_by_target[f"{row['target_label']}|{status}"] += 1
        status_by_partition[f"{row['partition']}|{status}"] += 1
        if status == "SUCCESS":
            successful += 1
    return {
        "schema_version": "libras-content-temporal-cache-audit.v1",
        "training_inventory_path": str(training_inventory),
        "training_inventory_sha256": _sha256(training_inventory),
        "cache_root": str(cache_root),
        "expected_records": len(expected),
        "cache_identities_matched": len(covered),
        "successful_feature_sequences": successful,
        "missing_cache_identities": len(missing),
        "unmatched_cache_identities": len(extra),
        "invalid_cache_entries": invalid,
        "status_by_source": dict(sorted(status_by_source.items())),
        "status_by_target_label": dict(sorted(status_by_target.items())),
        "status_by_partition": dict(sorted(status_by_partition.items())),
        "interpretation": "Metadata/provenance coverage only; no video was opened and cache failure is not a negative content label.",
    }


def iter_cached_temporal_sequences(training_inventory: Path, cache_root: Path):
    """Yield verified successful feature sequences for prepared rows, one at a time."""
    from libras_translation.model.temporal_activity import read_temporal_cache

    with training_inventory.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    cache_by_identity: dict[tuple[str, str, str, str], Path] = {}
    for cache_path in cache_root.glob("*.json"):
        try:
            payload = json.loads(cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        provenance = payload.get("provenance") or {}
        key = (
            str(provenance.get("source_dataset", "")),
            str(provenance.get("source_id", "")),
            str(provenance.get("parent_sha256", "")).casefold(),
            str(provenance.get("partition", "")),
        )
        if key not in cache_by_identity:
            cache_by_identity[key] = cache_path
    provenance_fields = (
        "source_dataset", "source_id", "source_label", "supervision_role",
        "evidence_reliability", "split_group", "partition",
    )
    for row in rows:
        key = (row["source_dataset"], row["source_id"], row["sha256"].casefold(), row["partition"])
        cache_path = cache_by_identity.get(key)
        if cache_path is None:
            continue
        payload = json.loads(cache_path.read_text(encoding="utf-8"))
        if payload.get("extraction_status") != "SUCCESS":
            continue
        expected = {field: row[field] for field in provenance_fields}
        expected["parent_sha256"] = row["sha256"]
        sequence, _ = read_temporal_cache(cache_path, expected_provenance=expected)
        yield row, sequence


def write_prepared_content_inventory(destination: Path, *, rows: list[dict[str, str]], report: dict) -> Path:
    """Create one new derived run directory; never overwrite an earlier run."""
    destination.mkdir(parents=True, exist_ok=False)
    csv_path = destination / "training-inventory.csv"
    json_path = destination / "inventory-report.json"
    fields = list(rows[0]) if rows else ["source_dataset", "source_id", "target_label"]
    with csv_path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    with json_path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    return destination


def build_read_only_inventory_report(
    *, manifests: Iterable[Path], frozen_inventory: Path,
    acquisition_manifests: Iterable[Path] = (),
) -> dict:
    """Build a JSON-serializable report from metadata only."""
    manifest_summaries = [summarize_manifest(path) for path in manifests]
    inventory = summarize_frozen_inventory(frozen_inventory)
    return {
        "schema_version": INVENTORY_SCHEMA,
        "scope": "READ_ONLY_METADATA_ONLY_NO_VIDEO_DECODE_OR_MUTATION",
        "manifests": [asdict(summary) for summary in manifest_summaries],
        "acquisitions": [
            asdict(summarize_acquisition_manifest(path)) for path in acquisition_manifests
        ],
        "frozen_activity_inventory": asdict(inventory),
        "inventory_validation": validate_frozen_inventory(frozen_inventory),
        "interpretation_limits": [
            "Source task labels and weak action labels retain their original reliability.",
            "Inventory counts do not establish Libras language identity or video suitability.",
            "A missing independent specialist reference prevents expert-reference performance estimates.",
            "This report does not verify media bytes against the manifest or open any video.",
        ],
    }


def write_read_only_inventory_report(
    destination: Path, *, manifests: Iterable[Path], frozen_inventory: Path,
    acquisition_manifests: Iterable[Path] = (),
) -> Path:
    """Write a new metadata report, refusing to replace an existing artifact."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    report = build_read_only_inventory_report(
        manifests=manifests, frozen_inventory=frozen_inventory,
        acquisition_manifests=acquisition_manifests,
    )
    with destination.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    return destination


def build_ipn_hand_candidate_inventory(
    *, videos_dir: Path, annotations_dir: Path, output_csv: Path,
) -> dict:
    """Build provenance-rich weak-candidate inventory from official IPN lists."""
    import csv

    if output_csv.exists():
        raise FileExistsError(output_csv)
    train_list = annotations_dir / "Video_TrainList.txt"
    test_list = annotations_dir / "Video_TestList.txt"
    metadata_path = annotations_dir / "metadata.csv"
    annotation_path = annotations_dir / "Annot_List.txt"
    required = (train_list, test_list, metadata_path, annotation_path)
    missing = [str(item) for item in required if not item.is_file()]
    if missing:
        raise FileNotFoundError(f"Arquivos oficiais de anotação ausentes: {missing}")

    def read_video_list(item: Path) -> set[str]:
        values = set()
        for line in item.read_text(encoding="utf-8-sig").splitlines():
            if line.strip():
                values.add(line.split("\t", 1)[0].strip() + ".avi")
        return values

    train_ids, test_ids = read_video_list(train_list), read_video_list(test_list)
    if train_ids & test_ids or len(train_ids) != 148 or len(test_ids) != 52:
        raise ValueError("A divisão oficial IPN Hand precisa conter 148 treino e 52 teste sem sobreposição")
    with metadata_path.open("r", encoding="utf-8-sig", newline="") as stream:
        metadata = {row["Video Name"] + ".avi": row for row in csv.DictReader(stream)}
    if set(metadata) != train_ids | test_ids:
        raise ValueError("metadata.csv e listas oficiais não cobrem os mesmos 200 vídeos")
    annotation_counts: dict[str, int] = {}
    annotation_labels: dict[str, set[str]] = {}
    with annotation_path.open("r", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            video_id = row["video"] + ".avi"
            annotation_counts[video_id] = annotation_counts.get(video_id, 0) + 1
            annotation_labels.setdefault(video_id, set()).add(row["label"])

    rows = []
    for video_id in sorted(train_ids | test_ids):
        source = videos_dir / video_id
        if not source.is_file():
            raise FileNotFoundError(source)
        digest = _sha256(source)
        partition = "train" if video_id in train_ids else "test"
        official_group = f"IPN_HAND_OFFICIAL_SUBJECT_DISJOINT_{partition.upper()}"
        rows.append({
            "source_dataset": "ipn-hand-raw", "source_id": video_id,
            "path": str(source.resolve()),
            "source_label": "IPN_HAND_HCI_GESTURES_AND_NATURAL_NON_GESTURE_INTERVALS",
            "source_label_kind": "HCI_GESTURE_VIDEO_WITH_INTERVAL_ANNOTATIONS",
            "signer_id": "UNKNOWN_NOT_A_SIGN_LANGUAGE_SIGNER_LABEL",
            "source_group": official_group, "supervision_role": "WEAK_NEGATIVE_CANDIDATE",
            "evidence_reliability": "IPN_HAND_HCI_GESTURE_OR_BACKGROUND_WEAK_CANDIDATE",
            "license": "CC BY 4.0 (official project statement)",
            "review_status": "NOT_SPECIALIST_REVIEWED", "specialist_reference": "False",
            "file_status": "PRESENT", "size_bytes": source.stat().st_size,
            "sha256": digest, "duplicate_group": digest,
            "split_group": official_group, "partition": partition,
            "source_archive_sha256": "SEE_ACQUISITION_MANIFEST_ARCHIVE_SET",
            "split_status": "INCLUDED", "exclusion_reason": "",
            "target_label": "WEAK_NON_SIGN_GESTURE_SOURCE_CANDIDATE",
            "target_label_reliability": "IPN_HAND_HCI_GESTURE_OR_BACKGROUND_WEAK_CANDIDATE",
            "split_group_key": official_group, "split_group_basis": "OFFICIAL_SUBJECT_DISJOINT_PARTITION",
            "annotation_segment_count": annotation_counts.get(video_id, 0),
            "annotation_labels": "|".join(sorted(annotation_labels.get(video_id, set()))),
            "official_split_source": "Video_TrainList.txt|Video_TestList.txt",
            "official_subject_disjoint_protocol": "DOCUMENTED_BY_IPN_HAND_PAPER",
        })
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return {
        "schema_version": "ipn-hand-weak-candidate-inventory.v1",
        "path": str(output_csv), "records": len(rows),
        "by_partition": {"train": len(train_ids), "test": len(test_ids)},
        "annotated_video_records": sum(bool(row["annotation_segment_count"]) for row in rows),
        "interpretation": "Weak HCI gesture/background candidates only; not expert-reviewed non-Libras labels.",
        "source_license": "CC BY 4.0 as stated by official project page",
    }


def combine_content_training_inventories(
    *, base_inventory: Path, additional_inventory: Path, output_csv: Path,
) -> dict:
    """Combine already-frozen inventories without making or changing splits."""
    if output_csv.exists():
        raise FileExistsError(output_csv)
    def load(path: Path) -> list[dict[str, str]]:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))
    base, additional = load(base_inventory), load(additional_inventory)
    required = {"source_dataset", "source_id", "sha256", "partition", "supervision_role",
                "evidence_reliability", "split_group", "split_status", "file_status"}
    for path, rows in ((base_inventory, base), (additional_inventory, additional)):
        if not rows or not required.issubset(rows[0]):
            raise ValueError(f"Inventário incompatível ou vazio: {path}")
    rows = base + additional
    identities = [(row["source_dataset"], row["source_id"]) for row in rows]
    if len(identities) != len(set(identities)):
        raise ValueError("source identity duplicada entre inventários")
    eligible = [row for row in rows if row["split_status"] == "INCLUDED" and row["file_status"] == "PRESENT"]
    group_partitions: dict[str, set[str]] = {}
    hash_partitions: dict[str, set[str]] = {}
    hash_labels: dict[str, set[str]] = {}
    parent_partitions: dict[str, set[str]] = {}
    hash_counts: Counter[str] = Counter()
    for row in eligible:
        group_partitions.setdefault(row["split_group"], set()).add(row["partition"])
        digest = row["sha256"].casefold()
        parent_digest = row.get("parent_sha256", "").strip().casefold() or digest
        if not re.fullmatch(r"[0-9a-f]{64}", parent_digest):
            raise ValueError("parent_sha256 inválido no inventário combinado")
        parent_partitions.setdefault(parent_digest, set()).add(row["partition"])
        hash_partitions.setdefault(digest, set()).add(row["partition"])
        hash_labels.setdefault(digest, set()).add(row["supervision_role"])
        hash_counts[digest] += 1
    if any(len(value) > 1 for value in group_partitions.values()):
        raise ValueError("split group cruza partições no inventário combinado")
    if any(len(value) > 1 for value in parent_partitions.values()):
        raise ValueError("parent/derivative lineage cruza partições no inventário combinado")
    if any(len(value) > 1 for value in hash_partitions.values()):
        raise ValueError("fingerprint cruza partições no inventário combinado")
    if any(len(value) > 1 for value in hash_labels.values()):
        raise ValueError("fingerprint tem rótulos fonte conflitantes")
    if any(value > 1 for value in hash_counts.values()):
        raise ValueError("fingerprint duplicado precisa ser reconciliado antes do merge")
    for partition in ("train", "validation", "test"):
        roles = {row["supervision_role"] for row in eligible if row["partition"] == partition}
        if roles != {"PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"}:
            raise ValueError(f"partição {partition} não contém as duas classes candidatas")
    fields = list(dict.fromkeys(key for row in rows for key in row))
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return {
        "schema_version": "libras-content-combined-training-inventory.v1",
        "path": str(output_csv), "records": len(rows), "eligible_records": len(eligible),
        "partition_policy": "REUSE_EXISTING_FROZEN_AND_OFFICIAL_SOURCE_SPLITS_NO_NEW_RANDOM_SPLIT",
        "by_source_and_partition": _counts(f"{row['source_dataset']}|{row['partition']}" for row in eligible),
        "by_role_and_partition": _counts(f"{row['supervision_role']}|{row['partition']}" for row in eligible),
        "expert_reference_denominators": "NOT_AVAILABLE",
        "interpretation": "Source labels retain weak/preliminary reliability; no row is specialist-reviewed by this merge.",
        "leakage_checks": "PASS_GROUP_AND_PARENT_HASH_PARTITION_DISJOINT",
    }


def main() -> int:
    """Run the default read-only inventory check from the app repository."""
    from libras_translation.config import Settings

    settings = Settings()
    parser = argparse.ArgumentParser(
        description="Resume inventários congelados sem abrir nem alterar vídeos."
    )
    parser.add_argument("--inventory", type=Path, help="CSV congelado da feature 011")
    parser.add_argument(
        "--manifest", action="append", type=Path,
        help="Manifesto de aquisição (pode ser repetido)",
    )
    parser.add_argument("--output", type=Path, help="Caminho novo para o relatório JSON")
    parser.add_argument(
        "--prepare-training", action="store_true",
        help="Preparar uma tabela fraca e derivada de treino usando splits congelados",
    )
    parser.add_argument("--training-output", type=Path, help="Diretório novo para inventário derivado")
    args = parser.parse_args()

    inventory = args.inventory or (
        settings.processed_data_dir / "signing-activity"
        / "source-inventory-20261207T040200Z-full-v2.csv"
    )
    manifests = args.manifest or [
        settings.manifests_dir / "v-librasil-raw.json",
        settings.manifests_dir / "minds-libras-raw.json",
    ]
    acquisition_manifests = [settings.raw_data_dir / "hmdb51-raw" / "acquisition.json"]
    if args.prepare_training:
        training_rows, training_report = prepare_content_training_inventory(inventory)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        training_output = args.training_output or (
            settings.processed_data_dir / "libras-identification" / f"training-inventory-{timestamp}"
        )
        output_dir = write_prepared_content_inventory(
            training_output, rows=training_rows, report=training_report
        )
        print(output_dir)
        return 0
    output = args.output
    if output is None:
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        output = (
            settings.processed_data_dir / "libras-identification" / "inventory"
            / f"feature015-metadata-inventory-{timestamp}.json"
        )
    written = write_read_only_inventory_report(
        output, manifests=manifests, frozen_inventory=inventory,
        acquisition_manifests=acquisition_manifests,
    )
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
