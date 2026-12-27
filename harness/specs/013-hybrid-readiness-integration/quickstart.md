# Quickstart: Hybrid Readiness Evidence

Run from `app/`:

```powershell
uv run libras modelo validar --video "C:\videos\exemplo.mp4" --perfil-tarefa "C:\config\traducao-gloss-free.json" --visuais
uv run libras modelo validar --pasta "C:\videos\dataset" --perfil-tarefa "C:\config\traducao-gloss-free.json"
uv run libras modelo validar --video "C:\videos\exemplo.mp4" --perfil-tarefa "C:\config\traducao-gloss-free.json" --referencias "C:\anotacoes\referencias.jsonl"
```

Example profile:

```json
{
  "schema_version": "libras-readiness-task-profile.v1",
  "profile_id": "gloss-free-supervised-v1",
  "training_purpose": "GLOSS_FREE_TRANSLATION_SUPERVISED",
  "text_target_requirement": "REQUIRED",
  "required_constructs": ["sign_activity", "language_identity", "text_target", "task_suitability"],
  "evidence_status": "DECLARED_UNVERIFIED"
}
```

Default output is a new run directory under `data/processed/readiness-assessments/`. The report has one record per video and descriptive folder counts. The detector is experimental and uncalibrated: activity does not prove Libras, continuous content, target correctness, or gloss-free readiness. The structural human-reference report still requires expert review. ACEITO is unavailable with current artifacts. Missing evidence stays explicit. No score, threshold, split, training, or translation is produced.

The JSONL report includes a complete `evidence.constructs` map. `UNKNOWN` means evidence is unavailable or unvalidated; `NOT_APPLICABLE` is emitted for a target only when the declared task says text is not required. A candidate activity prediction without task context requests review. For a supervised translation profile, unreviewed target absence and disagreeing reference claims request specialist review; only validated absence is eligible to reject. Structural reference validation never certifies a human judgment.

Technical preflight/visual tools may report unavailable or error status when their executables or required filters are absent. The detector can still produce an experimental activity prediction, but missing visual evidence remains explicit and cannot support acceptance.
