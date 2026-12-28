# TRD — Technical Requirements Document

## 1. Technology Requirements
- React + TypeScript frontend.
- Python + FastAPI backend.
- PostgreSQL/Cloud SQL.
- Google Cloud Storage.
- Pub/Sub.
- Cloud Run.
- Document AI OCR.
- Vertex AI Gemini.
- Docker.
- Existing Polaris authentication/integration where available.

## 2. API Requirements
- REST/JSON.
- OpenAPI documentation.
- OAuth/OIDC-compatible authentication.
- RBAC middleware.
- Request validation using Pydantic.
- Correlation IDs.
- Idempotency keys for evaluation jobs.

## 3. AI Requirements
- Structured JSON output.
- Temperature/model settings controlled centrally.
- Prompt versioning.
- Model version logging.
- Token/cost tracking.
- Retry policy.
- Timeout policy.
- Maximum output limits.
- Fallback model/mentor-review policy.

## 4. OCR Requirements
- Typed and handwritten text.
- Page-level coordinates.
- OCR confidence.
- Preprocessing for skew, contrast and low-resolution scans.
- Preserve original document.

## 5. AI Safety/Quality Requirements
The evaluator must:
- use only supplied evidence;
- not infer missing student work;
- not award marks above maximum;
- not fabricate citations/evidence;
- flag ambiguity;
- distinguish OCR uncertainty from student error;
- preserve original extracted answer.

## 6. Performance
Target for a typical 5-page submission:
- upload acknowledgment <2 seconds;
- queueing <5 seconds;
- OCR/evaluation target <5 minutes;
- mentor page load <2 seconds for normal cases.

These are targets for MVP and should be benchmarked with real Polaris workloads.

## 7. Security
- TLS.
- Encryption at rest.
- RBAC.
- tenant/course-level authorization.
- signed URLs.
- secrets management.
- audit logs.
- data retention/deletion policy.
- dependency and container scanning.

## 8. Data Retention
Configurable:
- original submission;
- OCR output;
- AI evaluation;
- audit events.
Deletion must be soft-delete/audit-aware where academic retention rules require it.

## 9. Integration
LMS:
- assignment ID mapping;
- student ID mapping;
- submission event;
- grade update;
- feedback update;
- retry/reconciliation.

## 10. CI/CD
Pipeline:
lint → unit tests → security scan → build → integration tests → deploy staging → evaluation benchmark → approval → production.

## 11. AI Evaluation Benchmark
Maintain a golden dataset of mentor-graded assignments.
Track:
- exact/acceptable score agreement;
- mean absolute score error;
- criterion agreement;
- false acceptance;
- false rejection;
- OCR accuracy;
- escalation rate.

Production model/prompt changes require regression testing against the golden dataset.
