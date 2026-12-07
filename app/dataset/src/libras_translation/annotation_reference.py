"""Read-only structural validation for specialist annotation exchange files."""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import tempfile
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, TypedDict

from .config import Settings

SCHEMA_VERSION = "libras-readiness-reference.v1"
REPORT_SCHEMA_VERSION = "libras-readiness-reference-validation.v1"
REPORT_FILENAME = "annotation_reference_validation.json"
_IDENTIFIER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")
_SHA256 = re.compile(r"^[A-Fa-f0-9]{64}$")
_CONSTRUCTS = {
    "sign_activity": {"PRESENT", "ABSENT", "MIXED", "UNKNOWN"},
    "language_identity": {"LIBRAS", "OTHER_SIGN_LANGUAGE", "GESTURE_OR_MIME", "UNKNOWN"},
    "domain_status": {"IN_DOMAIN", "OUT_OF_DOMAIN", "MIXED", "UNKNOWN"},
    "task_suitability": {"PASS", "FAIL", "UNKNOWN"},
    "text_target": {"PRESENT", "ABSENT", "UNKNOWN", "NOT_APPLICABLE"},
}
_ROOT_KEYS = {
    "schema_version", "evidence_id", "evidence_kind", "source", "protocol",
    "construct", "judgment", "annotator", "annotated_at", "segments",
    "confidence", "uncertainty_note", "target_evidence", "task_context",
    "adjudication",
}


class ReferenceRecord(TypedDict, total=False):
    schema_version: str
    evidence_id: str
    evidence_kind: str
    source: dict[str, Any]
    protocol: dict[str, Any]
    construct: str
    judgment: Any
    annotator: dict[str, Any]
    annotated_at: str
    segments: list[dict[str, Any]]
    confidence: dict[str, Any]
    uncertainty_note: str
    target_evidence: dict[str, Any]
    task_context: str
    adjudication: dict[str, Any]


class ValidationFinding(TypedDict):
    line: int
    evidence_id: str | None
    field: str | None
    code: str
    severity: str


def _is_identifier(value: Any) -> bool:
    return isinstance(value, str) and _IDENTIFIER.fullmatch(value) is not None


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _atomic_json_no_overwrite(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as output:
            json.dump(payload, output, ensure_ascii=False, indent=2, sort_keys=True)
            output.write("\n")
            output.flush()
            os.fsync(output.fileno())
        os.link(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def _finding(
    findings: list[ValidationFinding],
    *,
    line: int,
    evidence_id: Any,
    code: str,
    field: str | None = None,
    severity: str = "ERROR",
) -> None:
    findings.append({
        "line": line,
        "evidence_id": evidence_id if _is_identifier(evidence_id) else None,
        "field": field,
        "code": code,
        "severity": severity,
    })


def _keys_are_allowed(
    value: Any,
    allowed: set[str],
    *,
    findings: list[ValidationFinding],
    line: int,
    evidence_id: Any,
    field: str,
) -> bool:
    if not isinstance(value, dict):
        _finding(findings, line=line, evidence_id=evidence_id, field=field, code="OBJECT_REQUIRED")
        return False
    valid = True
    for key in value:
        if key not in allowed:
            # Unknown keys are untrusted input too; avoid copying their names
            # into diagnostics, where they could contain identifying content.
            _finding(findings, line=line, evidence_id=evidence_id, field=field, code="UNKNOWN_FIELD")
            valid = False
    return valid


def _required_identifier(
    value: Any,
    *,
    findings: list[ValidationFinding],
    line: int,
    evidence_id: Any,
    field: str,
) -> bool:
    if not _is_identifier(value):
        _finding(findings, line=line, evidence_id=evidence_id, field=field, code="INVALID_IDENTIFIER")
        return False
    return True


def _timezone_aware(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def _valid_judgment(construct: Any, judgment: Any) -> bool:
    if not isinstance(construct, str) or not isinstance(judgment, str):
        return False
    if construct == "visual_quality":
        return bool(judgment.strip())
    return construct in _CONSTRUCTS and judgment in _CONSTRUCTS[construct]


def _validate_segments(
    segments: Any,
    *,
    findings: list[ValidationFinding],
    line: int,
    evidence_id: Any,
) -> tuple[list[tuple[float, float]], bool]:
    if segments is None:
        return [], True
    if not isinstance(segments, list):
        _finding(findings, line=line, evidence_id=evidence_id, field="segments", code="LIST_REQUIRED")
        return [], False
    parsed: list[tuple[float, float]] = []
    valid = True
    seen: set[tuple[float, float]] = set()
    for index, segment in enumerate(segments):
        field = f"segments[{index}]"
        if not _keys_are_allowed(
            segment,
            {"start_time_s", "end_time_s"},
            findings=findings,
            line=line,
            evidence_id=evidence_id,
            field=field,
        ):
            valid = False
            continue
        start = segment.get("start_time_s")
        end = segment.get("end_time_s")
        if isinstance(start, bool) or isinstance(end, bool):
            valid = False
        else:
            if not isinstance(start, (int, float)) or not isinstance(end, (int, float)):
                valid = False
            else:
                start_value, end_value = float(start), float(end)
                if not math.isfinite(start_value) or not math.isfinite(end_value) or start_value < 0 or end_value <= start_value:
                    valid = False
                elif (start_value, end_value) in seen:
                    _finding(findings, line=line, evidence_id=evidence_id, field=field, code="DUPLICATE_SEGMENT")
                    valid = False
                else:
                    seen.add((start_value, end_value))
                    parsed.append((start_value, end_value))
                    continue
        _finding(findings, line=line, evidence_id=evidence_id, field=field, code="INVALID_SEGMENT")
    return parsed, valid


def _validate_record(
    row: Any,
    *,
    line: int,
    seen_ids: set[str],
    findings: list[ValidationFinding],
) -> tuple[dict[str, Any] | None, str | None, bool]:
    if not isinstance(row, dict):
        _finding(findings, line=line, evidence_id=None, field=None, code="OBJECT_REQUIRED")
        return None, None, False

    evidence_id = row.get("evidence_id")
    valid = _keys_are_allowed(
        row,
        _ROOT_KEYS | ({"prediction"} if row.get("evidence_kind") == "MODEL_PREDICTION" else set()),
        findings=findings,
        line=line,
        evidence_id=evidence_id,
        field="record",
    )
    required = {"schema_version", "evidence_id", "evidence_kind", "source", "protocol", "construct", "judgment", "annotator", "annotated_at"}
    for key in required - row.keys():
        _finding(findings, line=line, evidence_id=evidence_id, field=key, code="REQUIRED_FIELD_MISSING")
        valid = False

    if row.get("schema_version") != SCHEMA_VERSION:
        _finding(findings, line=line, evidence_id=evidence_id, field="schema_version", code="UNSUPPORTED_SCHEMA_VERSION")
        valid = False
    if not _required_identifier(evidence_id, findings=findings, line=line, evidence_id=evidence_id, field="evidence_id"):
        valid = False
    elif evidence_id in seen_ids:
        _finding(findings, line=line, evidence_id=evidence_id, field="evidence_id", code="DUPLICATE_EVIDENCE_ID")
        valid = False
    else:
        seen_ids.add(evidence_id)

    evidence_kind = row.get("evidence_kind")
    if not isinstance(evidence_kind, str) or evidence_kind not in {"HUMAN_REFERENCE", "MODEL_PREDICTION"}:
        _finding(findings, line=line, evidence_id=evidence_id, field="evidence_kind", code="UNKNOWN_EVIDENCE_KIND")
        valid = False
    elif evidence_kind == "MODEL_PREDICTION":
        _finding(findings, line=line, evidence_id=evidence_id, field="evidence_kind", code="MODEL_OUTPUT_EXCLUDED", severity="INFO")

    source = row.get("source")
    if _keys_are_allowed(source, {"dataset_id", "video_id", "video_sha256"}, findings=findings, line=line, evidence_id=evidence_id, field="source"):
        for key in ("dataset_id", "video_id"):
            if not _required_identifier(source.get(key), findings=findings, line=line, evidence_id=evidence_id, field=f"source.{key}"):
                valid = False
        digest = source.get("video_sha256")
        if not isinstance(digest, str) or _SHA256.fullmatch(digest) is None:
            _finding(findings, line=line, evidence_id=evidence_id, field="source.video_sha256", code="INVALID_FINGERPRINT")
            valid = False
    else:
        valid = False

    protocol = row.get("protocol")
    if _keys_are_allowed(protocol, {"id", "version"}, findings=findings, line=line, evidence_id=evidence_id, field="protocol"):
        for key in ("id", "version"):
            if not _required_identifier(protocol.get(key), findings=findings, line=line, evidence_id=evidence_id, field=f"protocol.{key}"):
                valid = False
    else:
        valid = False

    construct = row.get("construct")
    if not isinstance(construct, str) or construct not in {*_CONSTRUCTS, "visual_quality"}:
        _finding(findings, line=line, evidence_id=evidence_id, field="construct", code="UNKNOWN_CONSTRUCT")
        valid = False
    elif not _valid_judgment(construct, row.get("judgment")):
        _finding(findings, line=line, evidence_id=evidence_id, field="judgment", code="INVALID_JUDGMENT")
        valid = False

    annotator = row.get("annotator")
    if _keys_are_allowed(annotator, {"annotator_id", "qualification_ref"}, findings=findings, line=line, evidence_id=evidence_id, field="annotator"):
        for key in ("annotator_id", "qualification_ref"):
            if not _required_identifier(annotator.get(key), findings=findings, line=line, evidence_id=evidence_id, field=f"annotator.{key}"):
                valid = False
    else:
        valid = False

    if not _timezone_aware(row.get("annotated_at")):
        _finding(findings, line=line, evidence_id=evidence_id, field="annotated_at", code="INVALID_TIMESTAMP")
        valid = False

    segments, segments_valid = _validate_segments(row.get("segments", []), findings=findings, line=line, evidence_id=evidence_id)
    valid = valid and segments_valid

    if "confidence" in row:
        confidence = row["confidence"]
        if _keys_are_allowed(confidence, {"value", "scale_id"}, findings=findings, line=line, evidence_id=evidence_id, field="confidence"):
            confidence_value = confidence.get("value")
            if isinstance(confidence_value, bool) or not isinstance(confidence_value, (str, int, float)) or (isinstance(confidence_value, float) and not math.isfinite(confidence_value)):
                _finding(findings, line=line, evidence_id=evidence_id, field="confidence.value", code="INVALID_CONFIDENCE_VALUE")
                valid = False
            if not _is_identifier(confidence.get("scale_id")):
                _finding(findings, line=line, evidence_id=evidence_id, field="confidence.scale_id", code="CONFIDENCE_SCALE_REQUIRED")
                valid = False
        else:
            valid = False

    if "uncertainty_note" in row and not isinstance(row["uncertainty_note"], str):
        _finding(findings, line=line, evidence_id=evidence_id, field="uncertainty_note", code="INVALID_UNCERTAINTY_NOTE")
        valid = False

    if construct == "task_suitability" and not _required_identifier(row.get("task_context"), findings=findings, line=line, evidence_id=evidence_id, field="task_context"):
        valid = False
    if construct != "task_suitability" and "task_context" in row:
        _finding(findings, line=line, evidence_id=evidence_id, field="task_context", code="UNEXPECTED_FIELD_FOR_CONSTRUCT")
        valid = False

    target_semantics = None
    if construct == "text_target":
        target = row.get("target_evidence")
        if not _keys_are_allowed(target, {"task_requires_text", "target_language", "pairing_ref"}, findings=findings, line=line, evidence_id=evidence_id, field="target_evidence"):
            valid = False
        else:
            task_requires_text = target.get("task_requires_text")
            target_language = target.get("target_language")
            pairing_ref = target.get("pairing_ref")
            if not isinstance(task_requires_text, bool):
                _finding(findings, line=line, evidence_id=evidence_id, field="target_evidence.task_requires_text", code="BOOLEAN_REQUIRED")
                valid = False
            if row.get("judgment") == "PRESENT":
                if not task_requires_text or not _is_identifier(target_language) or not _is_identifier(pairing_ref):
                    _finding(findings, line=line, evidence_id=evidence_id, field="target_evidence", code="TARGET_PROVENANCE_REQUIRED")
                    valid = False
                else:
                    target_semantics = "EVIDENCE_DECLARED"
            elif row.get("judgment") == "ABSENT":
                if not task_requires_text:
                    _finding(findings, line=line, evidence_id=evidence_id, field="judgment", code="TARGET_ABSENCE_REQUIRES_TEXT_TASK")
                    valid = False
                else:
                    target_semantics = "FAIL"
            elif row.get("judgment") == "UNKNOWN":
                if not task_requires_text:
                    _finding(findings, line=line, evidence_id=evidence_id, field="judgment", code="UNKNOWN_TARGET_REQUIRES_TEXT_TASK")
                    valid = False
                else:
                    target_semantics = "INSUFFICIENT EVIDENCE"
            elif row.get("judgment") == "NOT_APPLICABLE":
                if task_requires_text:
                    _finding(findings, line=line, evidence_id=evidence_id, field="judgment", code="NOT_APPLICABLE_CONFLICTS_WITH_TASK")
                    valid = False
                else:
                    target_semantics = "NOT APPLICABLE"
    elif "target_evidence" in row:
        _finding(findings, line=line, evidence_id=evidence_id, field="target_evidence", code="UNEXPECTED_FIELD_FOR_CONSTRUCT")
        valid = False

    adjudication = row.get("adjudication")
    if adjudication is not None:
        allowed = {"adjudication_id", "adjudicator_id", "protocol_version", "outcome", "adjudicated_at", "judgment_ids"}
        if _keys_are_allowed(adjudication, allowed, findings=findings, line=line, evidence_id=evidence_id, field="adjudication"):
            for key in ("adjudication_id", "adjudicator_id", "protocol_version"):
                if not _required_identifier(adjudication.get(key), findings=findings, line=line, evidence_id=evidence_id, field=f"adjudication.{key}"):
                    valid = False
            if not _valid_judgment(construct, adjudication.get("outcome")):
                _finding(findings, line=line, evidence_id=evidence_id, field="adjudication.outcome", code="INVALID_ADJUDICATION_OUTCOME")
                valid = False
            if not _timezone_aware(adjudication.get("adjudicated_at")):
                _finding(findings, line=line, evidence_id=evidence_id, field="adjudication.adjudicated_at", code="INVALID_TIMESTAMP")
                valid = False
            judgment_ids = adjudication.get("judgment_ids")
            if not isinstance(judgment_ids, list) or len(judgment_ids) < 2 or any(not _is_identifier(item) for item in judgment_ids) or len(set(judgment_ids)) != len(judgment_ids):
                _finding(findings, line=line, evidence_id=evidence_id, field="adjudication.judgment_ids", code="INVALID_ADJUDICATION_LINKS")
                valid = False
        else:
            valid = False

    if evidence_kind == "MODEL_PREDICTION":
        # Never expose the prediction, confidence, prompt or raw values in the reference report.
        return None, evidence_kind, valid
    if not valid:
        return None, evidence_kind, False

    record_projection: dict[str, Any] = {
        "line": line,
        "evidence_id": evidence_id,
        "evidence_kind": evidence_kind,
        "source": {"dataset_id": source["dataset_id"], "video_id": source["video_id"], "video_sha256": source["video_sha256"].lower()},
        "protocol": dict(protocol),
        "construct": construct,
        "judgment": row["judgment"],
        "annotator_id": annotator["annotator_id"],
        "qualification_ref": annotator["qualification_ref"],
        "annotated_at": row["annotated_at"],
        "segments": [{"start_time_s": start, "end_time_s": end} for start, end in segments],
        "confidence_scale_id": row["confidence"]["scale_id"] if "confidence" in row else None,
        "uncertainty_note_present": bool(row.get("uncertainty_note")),
        "adjudication": dict(adjudication) if adjudication is not None else None,
    }
    if target_semantics is not None:
        record_projection["target_requirement_state"] = target_semantics
    if construct == "task_suitability":
        record_projection["task_context"] = row["task_context"]
    return record_projection, evidence_kind, True


def _comparison_key(record: dict[str, Any]) -> tuple[Any, ...]:
    source = record["source"]
    segments = tuple((item["start_time_s"], item["end_time_s"]) for item in record["segments"])
    return source["dataset_id"], source["video_id"], source["video_sha256"].lower(), record["construct"], segments


def _compare_records(records: list[dict[str, Any]], findings: list[ValidationFinding]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    by_source_construct: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    by_unit: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for record in records:
        source = record["source"]
        by_source_construct.setdefault((source["dataset_id"], source["video_id"], source["video_sha256"].lower(), record["construct"]), []).append(record)
        by_unit.setdefault(_comparison_key(record), []).append(record)

    alignment_reviews: list[dict[str, Any]] = []
    for (_dataset, _video, _source_sha, _construct), group in by_source_construct.items():
        segment_shapes = {tuple((item["start_time_s"], item["end_time_s"]) for item in record["segments"]) for record in group}
        if len(segment_shapes) > 1:
            ids = sorted(record["evidence_id"] for record in group)
            alignment_reviews.append({"judgment_ids": ids, "status": "SEGMENT_ALIGNMENT_REVIEW_REQUIRED"})

    disagreements: list[dict[str, Any]] = []
    for group in by_unit.values():
        annotator_ids = [record["annotator_id"] for record in group]
        if len(annotator_ids) != len(set(annotator_ids)):
            findings.append({
                "line": min(record["line"] for record in group),
                "evidence_id": None,
                "field": "annotator.annotator_id",
                "code": "DUPLICATE_ANNOTATOR_UNIT",
                "severity": "WARNING",
            })
        judgment_values = {json.dumps(record["judgment"], sort_keys=True, ensure_ascii=False) for record in group}
        if len(judgment_values) <= 1:
            continue
        ids = sorted(record["evidence_id"] for record in group)
        adjudication = None
        valid_adjudication = False
        for record in group:
            event = record.get("adjudication")
            if event is None or not set(ids).issubset(set(event["judgment_ids"])):
                continue
            adjudication = event
            valid_adjudication = event["outcome"] in {candidate["judgment"] for candidate in group}
            break
        disagreements.append({
            "judgment_ids": ids,
            "status": "ADJUDICATION_RECORDED_REQUIRES_HUMAN_REVIEW" if valid_adjudication else "UNRESOLVED_HUMAN_REVIEW",
            "adjudication_id": adjudication["adjudication_id"] if valid_adjudication else None,
            "outcome": adjudication["outcome"] if valid_adjudication else None,
        })
    return disagreements, alignment_reviews


def _validate_signoff_links(records: list[dict[str, Any]], findings: list[ValidationFinding]) -> None:
    by_id = {record["evidence_id"]: record for record in records}
    for record in records:
        event = record.get("adjudication")
        if event is None:
            continue
        line = record["line"]
        linked = [by_id.get(item) for item in event["judgment_ids"]]
        unit = _comparison_key(record)
        if any(item is None or _comparison_key(item) != unit for item in linked):
            _finding(findings, line=line, evidence_id=record["evidence_id"], field="adjudication.judgment_ids", code="ADJUDICATION_LINK_MISMATCH")


def validate_annotation_file(
    input_path: Path,
    output_root: Path,
    *,
    validation_id: str | None = None,
) -> dict[str, Any]:
    """Validate one JSONL file structurally and write a derived report."""
    source_path = Path(input_path).expanduser().resolve()
    if not source_path.is_file():
        raise FileNotFoundError("O arquivo de referências informado não existe ou não é legível.")
    if not os.access(source_path, os.R_OK):
        raise PermissionError("Não há permissão de leitura para o arquivo de referências.")

    destination_root = Path(output_root).expanduser().resolve()
    raw_root = Settings().raw_data_dir.resolve()
    if _is_within(destination_root, raw_root):
        raise ValueError("O relatório derivado não pode ser salvo em data/raw/.")
    if destination_root == source_path or destination_root.is_file():
        raise ValueError("O destino do relatório deve ser um diretório derivado separado do arquivo de entrada.")

    run_id = validation_id or uuid.uuid4().hex
    if not run_id or any(char not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for char in run_id):
        raise ValueError("O identificador da validação contém caracteres inválidos.")
    report_path = destination_root / run_id / REPORT_FILENAME
    if report_path.exists():
        raise FileExistsError("O relatório já existe e não será sobrescrito.")

    before_stat = source_path.stat()
    input_digest = _sha256_file(source_path)
    findings: list[ValidationFinding] = []
    parsed_records: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    records_seen = 0
    human_references = 0
    non_references = 0
    invalid_records = 0
    target_semantics: list[dict[str, str]] = []

    try:
        with source_path.open("r", encoding="utf-8", errors="strict", newline=None) as input_file:
            for line_number, line_text in enumerate(input_file, start=1):
                records_seen += 1
                try:
                    row = json.loads(line_text)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    _finding(findings, line=line_number, evidence_id=None, field=None, code="INVALID_JSONL_LINE")
                    invalid_records += 1
                    continue
                before_findings = len(findings)
                record, kind, valid = _validate_record(row, line=line_number, seen_ids=seen_ids, findings=findings)
                new_findings = findings[before_findings:]
                has_error = any(item["severity"] == "ERROR" for item in new_findings)
                if not valid or has_error:
                    invalid_records += 1
                    continue
                if kind == "MODEL_PREDICTION":
                    non_references += 1
                    continue
                human_references += 1
                assert record is not None
                parsed_records.append(record)
                if "target_requirement_state" in record:
                    target_semantics.append({
                        "evidence_id": record["evidence_id"],
                        "target_requirement_state": record["target_requirement_state"],
                    })
    except UnicodeDecodeError as exc:
        raise ValueError("O arquivo de referências não está codificado em UTF-8 válido.") from exc

    if records_seen == 0:
        _finding(findings, line=1, evidence_id=None, field=None, code="EMPTY_EXCHANGE")
        invalid_records += 1

    after_stat = source_path.stat()
    if (before_stat.st_size != after_stat.st_size or before_stat.st_mtime_ns != after_stat.st_mtime_ns or input_digest != _sha256_file(source_path)):
        raise RuntimeError("O arquivo de referências mudou durante a validação; nenhum relatório foi gravado.")

    _validate_signoff_links(parsed_records, findings)
    if any(item["code"] == "ADJUDICATION_LINK_MISMATCH" for item in findings):
        invalid_records += 1
    disagreements, alignment_reviews = _compare_records(parsed_records, findings)
    has_errors = invalid_records > 0 or any(item["severity"] == "ERROR" for item in findings)
    report = {
        "schema_version": REPORT_SCHEMA_VERSION,
        "validation_id": run_id,
        "validator_version": "annotation-reference-structural-v1",
        "input": {"sha256": input_digest, "size_bytes": before_stat.st_size},
        "validated_at": datetime.now().astimezone().isoformat(),
        "structural_status": "INVALID" if has_errors else "STRUCTURALLY_VALID",
        "expert_review_status": "REQUIRED",
        "records_seen": records_seen,
        "human_reference_records": human_references,
        "non_reference_records": non_references,
        "invalid_records": invalid_records,
        "records": parsed_records,
        "target_semantics": target_semantics,
        "findings": findings,
        "disagreements": disagreements,
        "segment_alignment_reviews": alignment_reviews,
        "interpretation_limits": [
            "A validação confirma apenas estrutura e regras declaradas; não verifica correção, expertise, representatividade, adequação amostral, gold status ou validade científica.",
            "Fingerprints dos vídeos são declarações do arquivo de entrada e não foram verificados contra mídia.",
            "Predições automáticas não são referências humanas; discordâncias e incerteza não são resolvidas automaticamente.",
            "Nenhum vídeo foi aberto; não foram criados splits, pesos, threshold, score ou decisão global de readiness.",
        ],
    }
    _atomic_json_no_overwrite(report_path, report)
    report["report_path"] = str(report_path)
    return report
