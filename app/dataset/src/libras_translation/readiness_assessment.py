from __future__ import annotations

import re
from typing import Any

PROFILE_SCHEMA = "libras-readiness-task-profile.v1"
ASSESSMENT_SCHEMA = "libras-hybrid-readiness-assessment.v1"
DECISIONS = {
    "ACCEPTED": "ACEITO",
    "REVIEW_REQUIRED": "REVISÃO NECESSÁRIA",
    "REJECTED": "REJEITADO",
    "INSUFFICIENT_EVIDENCE": "EVIDÊNCIAS INSUFICIENTES",
}
_ALLOWED_PURPOSES = {
    "GLOSS_FREE_TRANSLATION_SUPERVISED",
    "ISOLATED_SIGN_RECOGNITION",
    "OTHER_DECLARED_TASK",
}
_ALLOWED_TARGET_REQUIREMENTS = {"REQUIRED", "NOT_REQUIRED", "UNKNOWN"}
_ALLOWED_CONSTRUCTS = {
    "technical_metadata",
    "visual_quality",
    "sign_activity",
    "language_identity",
    "domain_status",
    "text_target",
    "task_suitability",
    "temporal_suitability",
    "model_compatibility",
}
_PROFILE_KEYS = {
    "schema_version",
    "profile_id",
    "training_purpose",
    "text_target_requirement",
    "required_constructs",
    "evidence_status",
}
_SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")
_VALIDATED_SOURCE_KINDS = {
    "VALIDATED_MODEL",
    "HUMAN_REFERENCE",
    "DETERMINISTIC_OBSERVATION",
    "APPROVED_TASK_PROFILE",
}


def validate_task_profile(profile: dict[str, Any]) -> dict[str, Any]:
    """Validate a declared task profile without upgrading its evidence status."""
    if not isinstance(profile, dict):
        raise ValueError("O perfil da tarefa deve ser um objeto JSON.")
    if set(profile) != _PROFILE_KEYS:
        raise ValueError("O perfil deve conter exatamente os campos definidos no contrato.")
    if profile.get("schema_version") != PROFILE_SCHEMA:
        raise ValueError("Versão de perfil de tarefa incompatível.")
    if not isinstance(profile.get("profile_id"), str) or not _SAFE_ID.fullmatch(profile["profile_id"]):
        raise ValueError("profile_id inválido.")
    purpose = profile.get("training_purpose")
    target_requirement = profile.get("text_target_requirement")
    if purpose not in _ALLOWED_PURPOSES:
        raise ValueError("training_purpose não reconhecido.")
    if target_requirement not in _ALLOWED_TARGET_REQUIREMENTS:
        raise ValueError("text_target_requirement não reconhecido.")
    if purpose == "GLOSS_FREE_TRANSLATION_SUPERVISED" and target_requirement != "REQUIRED":
        raise ValueError("Tradução gloss-free supervisionada exige text_target_requirement=REQUIRED.")
    constructs = profile.get("required_constructs")
    if (
        not isinstance(constructs, list)
        or not constructs
        or any(not isinstance(item, str) or item not in _ALLOWED_CONSTRUCTS for item in constructs)
        or len(set(constructs)) != len(constructs)
    ):
        raise ValueError("required_constructs deve ser uma lista não vazia, sem duplicatas e com nomes conhecidos.")
    if purpose == "GLOSS_FREE_TRANSLATION_SUPERVISED":
        required = {"sign_activity", "language_identity", "text_target", "task_suitability"}
        if not required.issubset(constructs):
            raise ValueError("O perfil de tradução supervisionada deve exigir atividade, identidade linguística, alvo textual e adequação à tarefa.")
    if profile.get("evidence_status") != "DECLARED_UNVERIFIED":
        raise ValueError("O perfil local deve permanecer DECLARED_UNVERIFIED.")
    return dict(profile)


def _evidence_is_validated(
    item: dict[str, Any],
    *,
    model_validation_status: str,
) -> bool:
    if item.get("validated") is not True or item.get("source_kind") not in _VALIDATED_SOURCE_KINDS:
        return False
    if item.get("source_kind") == "VALIDATED_MODEL" and model_validation_status != "SCIENTIFICALLY_VALIDATED":
        return False
    return True


def compose_decision(
    task_profile: dict[str, Any],
    evidence: dict[str, dict[str, Any]],
    *,
    model_validation_status: str,
) -> dict[str, Any]:
    """Compose a four-state decision from explicit, reliability-qualified evidence.

    This is not a score. Weak evidence remains weak; only evidence explicitly
    marked validated by a permitted source can satisfy a required construct.
    """
    profile = validate_task_profile(task_profile)
    if not isinstance(evidence, dict):
        raise ValueError("evidence deve ser um objeto indexado por construto.")
    required = list(profile["required_constructs"])
    missing: list[str] = []
    failed: list[str] = []
    review_reasons: list[str] = []
    target_item = evidence.get("text_target")
    text_target_status = target_item.get("status", "UNKNOWN") if isinstance(target_item, dict) else ("NOT_APPLICABLE" if profile["text_target_requirement"] == "NOT_REQUIRED" else "UNKNOWN")
    for construct in required:
        item = evidence.get(construct)
        if not isinstance(item, dict):
            missing.append(construct)
            continue
        status = item.get("status", "UNKNOWN")
        source_kind = item.get("source_kind", "UNKNOWN")
        validated = _evidence_is_validated(
            item,
            model_validation_status=model_validation_status,
        )
        if construct == "text_target":
            text_target_status = status
            if status == "NOT_APPLICABLE" and profile["text_target_requirement"] == "REQUIRED":
                review_reasons.append("TARGET_NOT_APPLICABLE_CONFLICTS_WITH_REQUIRED_TASK")
                continue
            if status == "ABSENT":
                if validated:
                    failed.append(construct)
                else:
                    review_reasons.append("UNREVIEWED_TARGET_ABSENCE_CLAIM")
                continue
            if status == "UNKNOWN":
                missing.append(construct)
                continue
            if status == "NOT_APPLICABLE" and profile["text_target_requirement"] == "NOT_REQUIRED":
                if not validated:
                    missing.append(construct)
                continue
            if status == "PRESENT" and not validated:
                review_reasons.append("UNVERIFIED_TARGET_PRESENCE_CLAIM")
                continue
        elif status == "FAIL" and validated:
            failed.append(construct)
            continue
        elif status in {"UNKNOWN", "UNAVAILABLE", "NOT_EVALUATED", None}:
            missing.append(construct)
            continue
        elif not validated:
            if status in {"CANDIDATE", "MIXED", "CONFLICT", "REVIEW_REQUIRED"} or source_kind == "HUMAN_REFERENCE_CLAIM":
                review_reasons.append(f"UNVALIDATED_{construct.upper()}_EVIDENCE")
            else:
                missing.append(construct)

    if profile["text_target_requirement"] == "REQUIRED" and "text_target" not in required:
        missing.append("text_target")
    if model_validation_status != "SCIENTIFICALLY_VALIDATED" and "sign_activity" in required:
        if "sign_activity" not in missing and "sign_activity" not in failed:
            missing.append("sign_activity_model_validation")

    if failed:
        decision = "REJECTED"
        rationale = ["VALIDATED_REQUIRED_CONSTRUCT_FAILED"]
    elif review_reasons:
        decision = "REVIEW_REQUIRED"
        rationale = sorted(set(review_reasons))
    elif missing:
        decision = "INSUFFICIENT_EVIDENCE"
        rationale = ["REQUIRED_EVIDENCE_UNAVAILABLE_OR_UNVALIDATED"]
    else:
        decision = "ACCEPTED"
        rationale = ["ALL_TASK_REQUIRED_CONSTRUCTS_VALIDATED"]

    recommendations = []
    if "task_profile" in missing:
        recommendations.append("Obter validação do perfil da tarefa por responsável autorizado.")
    if "language_identity" in missing:
        recommendations.append("Obter evidência validada de identidade da língua; atividade de sinalização não identifica Libras.")
    if "text_target" in missing:
        recommendations.append("Verificar existência, pareamento e qualidade do alvo textual exigido pela tarefa.")
    if "sign_activity_model_validation" in missing:
        recommendations.append("Tratar a saída do detector como experimental até avaliação independente com referência adequada.")
    if review_reasons:
        recommendations.append("Encaminhar a evidência declarada para revisão humana especializada antes de decidir.")
    if not recommendations and decision == "ACCEPTED":
        recommendations.append("Manter proveniência e contrato da tarefa junto ao conjunto.")

    return {
        "decision": decision,
        "decision_pt": DECISIONS[decision],
        "rationale": rationale,
        "missing_required_constructs": sorted(set(missing)),
        "failed_requirements": sorted(set(failed)),
        "text_target_status": text_target_status,
        "model_validation_status": model_validation_status,
        "recommendations": recommendations,
        "limitations": [
            "A decisão é limitada às evidências e ao perfil declarados nesta avaliação.",
            "Probabilidades do detector não são calibradas nem usadas como limiar.",
            "Atividade de sinalização, identidade de Libras e adequação gloss-free são construtos distintos.",
        ],
    }


def load_task_profile(path: "Any") -> dict[str, Any]:
    """Read a declared, unverified task profile from a local JSON file."""
    import json
    from pathlib import Path

    profile_path = Path(path).expanduser().resolve()
    if not profile_path.is_file():
        raise FileNotFoundError("O perfil da tarefa não existe ou não é um arquivo legível.")
    try:
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("O perfil da tarefa não contém JSON UTF-8 válido.") from exc
    return validate_task_profile(profile)


def _reference_evidence_for_video(video_sha256: str, report: dict[str, Any] | None) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    evidence: dict[str, dict[str, Any]] = {}
    matched: list[dict[str, str]] = []
    if not isinstance(report, dict):
        return evidence, {"status": "NOT_PROVIDED", "expert_review_status": "REQUIRED", "matched_records": matched}
    if report.get("structural_status") != "STRUCTURALLY_VALID":
        return evidence, {
            "status": "INVALID",
            "expert_review_status": report.get("expert_review_status", "REQUIRED"),
            "matched_records": matched,
        }
    for record in report.get("records", []):
        if not isinstance(record, dict) or record.get("evidence_kind") != "HUMAN_REFERENCE":
            continue
        source = record.get("source")
        if not isinstance(source, dict) or str(source.get("video_sha256", "")).lower() != video_sha256.lower():
            continue
        construct = record.get("construct")
        judgment = record.get("judgment")
        if construct not in _ALLOWED_CONSTRUCTS or not isinstance(judgment, str):
            continue
        matched.append({
            "evidence_id": str(record.get("evidence_id", "")),
            "construct": construct,
            "judgment": judgment,
        })
    by_construct: dict[str, list[str]] = {}
    for item in matched:
        by_construct.setdefault(item["construct"], []).append(item["judgment"])
    for construct, judgments in by_construct.items():
        distinct = set(judgments)
        status = next(iter(distinct)) if len(distinct) == 1 else "CONFLICT"
        evidence[construct] = {
            "status": status,
            "source_kind": "HUMAN_REFERENCE_CLAIM",
            "validated": False,
            "review_status": "REQUIRED",
            "evidence_ids": [
                row["evidence_id"] for row in matched if row["construct"] == construct
            ],
        }
    return evidence, {
        "status": "STRUCTURAL_CLAIMS_MATCHED" if matched else "NO_MATCHING_VIDEO_FINGERPRINT",
        "expert_review_status": report.get("expert_review_status", "REQUIRED"),
        "matched_records": matched,
    }


def build_video_assessment(
    video_path: "Any",
    activity_result: dict[str, Any],
    *,
    task_profile: dict[str, Any] | None,
    technical_result: dict[str, Any] | None = None,
    reference_report: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Compose one video report; component reliability is never upgraded."""
    import hashlib
    from datetime import datetime, timezone
    from pathlib import Path

    source_path = Path(video_path).expanduser().resolve()
    if not source_path.is_file():
        raise FileNotFoundError("O vídeo não existe ou não é um arquivo legível.")
    with source_path.open("rb") as source_stream:
        digest = hashlib.file_digest(source_stream, "sha256").hexdigest()
    reference_evidence, reference_summary = _reference_evidence_for_video(digest, reference_report)
    evidence = dict(reference_evidence)
    activity_label = str(activity_result.get("activity_status", "EVIDÊNCIAS INSUFICIENTES"))
    if "CANDIDATA" in activity_label:
        activity_status = "CANDIDATE"
    elif "SEM CANDIDATO" in activity_label:
        activity_status = "NO_CANDIDATE"
    else:
        activity_status = "UNKNOWN"
    activity_evidence = {
        "status": activity_status,
        "source_kind": "EXPERIMENTAL_MODEL_PREDICTION",
        "validated": False,
    }
    if "sign_activity" not in evidence:
        evidence["sign_activity"] = activity_evidence
    else:
        human_status = evidence["sign_activity"]["status"]
        if (human_status in {"PRESENT", "ABSENT"} and
                ((human_status == "PRESENT") != (activity_status == "CANDIDATE"))):
            evidence["sign_activity"] = {
                **evidence["sign_activity"],
                "status": "CONFLICT",
                "model_status": activity_status,
            }

    technical_status = "UNAVAILABLE"
    if isinstance(technical_result, dict):
        technical_status = technical_result.get("inspection", {}).get("status", "UNAVAILABLE")
    evidence.setdefault("technical_metadata", {
        "status": technical_status,
        "source_kind": "DETERMINISTIC_OBSERVATION",
        "validated": False,
    })
    visual = technical_result.get("visual_observations") if isinstance(technical_result, dict) else None
    if visual is not None:
        evidence.setdefault("visual_quality", {
            "status": visual.get("status", "UNAVAILABLE"),
            "source_kind": "DETERMINISTIC_OBSERVATION",
            "validated": False,
        })

    model_status = str(activity_result.get(
        "scientific_status", "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"
    ))
    if task_profile is None:
        candidate_review = activity_status == "CANDIDATE"
        decision_name = "REVIEW_REQUIRED" if candidate_review else "INSUFFICIENT_EVIDENCE"
        rationale = ["ACTIVITY_CANDIDATE_REQUIRES_LANGUAGE_REVIEW"] if candidate_review else ["TASK_PROFILE_NOT_PROVIDED"]
        recommendations = ["Declarar a finalidade e os requisitos da tarefa antes de avaliar prontidão."]
        if candidate_review:
            recommendations.append("Revisar se o movimento candidato corresponde a Libras e se o conteúdo atende à tarefa.")
        decision = {
            "decision": decision_name,
            "decision_pt": DECISIONS[decision_name],
            "rationale": rationale,
            "missing_required_constructs": [
                "task_profile", "language_identity", "text_target", "task_suitability"
            ],
            "failed_requirements": [],
            "text_target_status": "UNKNOWN",
            "model_validation_status": model_status,
            "recommendations": recommendations,
            "limitations": ["A atividade de sinalização não identifica Libras nem determina adequação gloss-free."],
        }
        profile_summary = None
    else:
        decision = compose_decision(
            task_profile,
            evidence,
            model_validation_status=model_status,
        )
        profile_summary = {
            "profile_id": task_profile["profile_id"],
            "training_purpose": task_profile["training_purpose"],
            "text_target_requirement": task_profile["text_target_requirement"],
            "evidence_status": task_profile["evidence_status"],
        }

    construct_evidence = {}
    for construct in sorted(_ALLOWED_CONSTRUCTS):
        item = evidence.get(construct)
        if isinstance(item, dict):
            construct_evidence[construct] = {
                "status": item.get("status", "UNKNOWN"),
                "source_kind": item.get("source_kind", "UNKNOWN"),
                "validated": item.get("validated") is True,
                "review_status": item.get("review_status"),
                "evidence_ids": item.get("evidence_ids", []),
            }
        elif construct == "text_target" and task_profile is not None and task_profile["text_target_requirement"] == "NOT_REQUIRED":
            construct_evidence[construct] = {
                "status": "NOT_APPLICABLE",
                "source_kind": "DECLARED_TASK_PROFILE",
                "validated": False,
                "review_status": None,
                "evidence_ids": [],
            }
        else:
            construct_evidence[construct] = {
                "status": "UNKNOWN",
                "source_kind": "NONE",
                "validated": False,
                "review_status": None,
                "evidence_ids": [],
            }

    safe_activity = {
        key: activity_result[key]
        for key in (
            "activity_status",
            "probability_preliminary_sign_activity_uncalibrated",
            "confidence_margin_uncalibrated",
            "evidence_reliability",
            "scientific_status",
            "model",
            "reason",
        )
        if key in activity_result
    }
    return {
        "schema_version": ASSESSMENT_SCHEMA,
        "assessment_id": f"{digest[:16]}",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "source": {
            "path": str(source_path),
            "sha256": digest,
            "size_bytes": source_path.stat().st_size,
        },
        "task_profile": profile_summary,
        "decision": decision["decision"],
        "decision_pt": decision["decision_pt"],
        "rationale": decision["rationale"],
        "evidence": {
            "constructs": construct_evidence,
            "sign_activity": construct_evidence["sign_activity"],
            "technical_metadata": evidence.get("technical_metadata"),
            "visual_quality": evidence.get("visual_quality"),
            "human_reference_claims": reference_summary,
        },
        "activity_prediction": safe_activity,
        "technical_inspection": technical_result,
        "visual_observations": visual,
        "missing_required_constructs": decision["missing_required_constructs"],
        "failed_requirements": decision["failed_requirements"],
        "text_target_status": decision["text_target_status"],
        "model_validation_status": decision["model_validation_status"],
        "limitations": decision["limitations"] + [
            "A validação estrutural de referências não autentica anotadores nem aprova seus julgamentos."
        ],
        "recommendations": decision["recommendations"],
    }


def assess_video_paths(video_paths: list["Any"], processor: Any) -> list[dict[str, Any]]:
    """Assess a deterministic path order and retain per-video processing failures."""
    from pathlib import Path

    results = []
    for path in sorted((Path(item) for item in video_paths), key=lambda item: item.as_posix().casefold()):
        try:
            results.append(processor(path))
        except Exception as exc:
            results.append({
                "schema_version": ASSESSMENT_SCHEMA,
                "source": {"path": str(path.resolve()), "sha256": None, "size_bytes": None},
                "decision": "INSUFFICIENT_EVIDENCE",
                "decision_pt": DECISIONS["INSUFFICIENT_EVIDENCE"],
                "rationale": [f"VIDEO_PROCESSING_FAILED_{type(exc).__name__.upper()}"],
                "missing_required_constructs": ["video_evidence"],
                "failed_requirements": [],
                "limitations": ["Nenhum conteúdo linguístico foi inferido a partir da falha de processamento."],
                "recommendations": ["Verificar o arquivo e repetir a avaliação somente após confirmar sua integridade."],
            })
    return results


def run_hybrid_assessment(
    video_paths: list["Any"],
    app_root: "Any",
    *,
    task_profile_path: "Any" = None,
    reference_path: "Any" = None,
    model_path: "Any" = None,
    temporal_model_path: "Any" = None,
    output_path: "Any" = None,
    visual_candidates: bool = False,
) -> dict[str, Any]:
    """Run bounded per-video evidence composition and publish an exclusive JSONL report."""
    import hashlib
    import json
    import os
    import tempfile
    import uuid
    from datetime import datetime, timezone
    from pathlib import Path

    from .model.activity_detector import predict_activity_paths
    from .model.temporal_activity import assess_temporal_paths
    from .annotation_reference import validate_annotation_file
    from .config import Settings
    from .video_readiness import inspect_video

    root = Path(app_root).expanduser().resolve()
    raw_root = Settings(root).raw_data_dir.resolve()
    processed_root = Settings(root).processed_data_dir.resolve()
    ordered_paths = sorted(
        (Path(item).expanduser().resolve() for item in video_paths),
        key=lambda item: item.as_posix().casefold(),
    )
    if not ordered_paths:
        raise ValueError("A entrada não contém vídeos suportados.")
    if any(not path.is_file() for path in ordered_paths):
        raise FileNotFoundError("Um ou mais caminhos de vídeo não existem ou não são arquivos legíveis.")
    if task_profile_path is None:
        profile = None
    else:
        profile = load_task_profile(task_profile_path)

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:8]
    run_root = processed_root / "readiness-assessments" / run_id
    destination = Path(output_path).expanduser().resolve() if output_path is not None else run_root / "assessment.jsonl"
    try:
        destination.relative_to(raw_root)
    except ValueError:
        pass
    else:
        raise ValueError("O relatório derivado não pode ser salvo em data/raw/.")
    if destination in ordered_paths or (task_profile_path is not None and destination == Path(task_profile_path).expanduser().resolve()):
        raise ValueError("A saída não pode substituir um vídeo ou perfil de entrada.")
    if destination.exists():
        raise FileExistsError("O relatório já existe e não será sobrescrito.")
    destination.parent.mkdir(parents=True, exist_ok=True)

    reference_report = None
    if reference_path is not None:
        reference_report = validate_annotation_file(
            Path(reference_path),
            run_root / "reference-validation",
            validation_id=run_id,
        )
    activity_results = predict_activity_paths(ordered_paths, root, model_path)
    activity_by_path = {
        Path(result.get("video", "")).expanduser().resolve(): result
        for result in activity_results
        if result.get("video")
    }
    temporal_by_path = {}
    if temporal_model_path is not None:
        temporal_results = assess_temporal_paths(ordered_paths, root, Path(temporal_model_path).expanduser().resolve())
        temporal_by_path = {
            Path(result["input_path"]).expanduser().resolve(): result
            for result in temporal_results
        }

    results: list[dict[str, Any]] = []
    for index, path in enumerate(ordered_paths):
        activity = activity_by_path.get(path, {
            "activity_status": "EVIDÊNCIAS INSUFICIENTES",
            "reason": "A inferência não retornou registro para este vídeo.",
            "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        })
        technical = None
        try:
            technical = inspect_video(
                path,
                run_root / "technical",
                assessment_id=f"video-{index:05d}",
                visual_candidates=visual_candidates,
            )
        except Exception as exc:
            technical = {
                "inspection": {"status": "ERROR", "error_code": f"TECHNICAL_INSPECTION_FAILED_{type(exc).__name__.upper()}"},
                "visual_observations": None,
            }
        try:
            assessment = build_video_assessment(
                path,
                activity,
                task_profile=profile,
                technical_result=technical,
                reference_report=reference_report,
            )
            if temporal_model_path is not None:
                assessment["temporal_activity_evidence"] = temporal_by_path.get(path, {
                    "schema_version": "temporal-assessment.v1",
                    "model": {"status": "UNAVAILABLE"}, "intervals": [],
                    "readiness_effect": "SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO",
                    "limitations": ["Evidência temporal não foi produzida para este vídeo."],
                })
            results.append(assessment)
        except Exception as exc:
            results.append({
                "schema_version": ASSESSMENT_SCHEMA,
                "source": {"path": str(path), "sha256": None, "size_bytes": None},
                "decision": "INSUFFICIENT_EVIDENCE",
                "decision_pt": DECISIONS["INSUFFICIENT_EVIDENCE"],
                "rationale": [f"ASSESSMENT_FAILED_{type(exc).__name__.upper()}"],
                "missing_required_constructs": ["video_evidence"],
                "failed_requirements": [],
                "limitations": ["Falha de composição preservada; nenhuma conclusão linguística foi inferida."],
                "recommendations": ["Verificar as evidências de entrada e repetir somente este vídeo."],
            })

    counts = {state: sum(row.get("decision") == state for row in results) for state in DECISIONS}
    fd, temporary_name = tempfile.mkstemp(prefix=f".{destination.name}.", suffix=".tmp", dir=destination.parent)
    temp_path = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            for row in results:
                stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temp_path, destination)
    finally:
        temp_path.unlink(missing_ok=True)
    return {
        "run_id": run_id,
        "output": destination,
        "run_directory": run_root,
        "results": results,
        "decision_counts": counts,
        "video_count": len(results),
        "model": str(model_path) if model_path is not None else "DEFAULT_EXPERIMENTAL_ACTIVITY_MODEL",
    }
