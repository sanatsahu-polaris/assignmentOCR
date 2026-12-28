# HLD — Polaris AI Assignment Evaluation Platform

## 1. Architecture Style
Use a modular application with independently deployable AI/evaluation workers where useful. Avoid unnecessary microservices and Kubernetes for MVP.

## 2. Proposed Stack
### Frontend
- React
- TypeScript
- Tailwind/MUI aligned to Polaris design system

### Backend
- Python
- FastAPI
- Pydantic
- SQLAlchemy

### AI
- Gemini on Vertex AI for multimodal/rubric evaluation
- LangChain only where orchestration/structured tool usage adds value
- LangGraph for multi-step evaluation workflows where state/retries/human review are required

### Document/ML
- Google Document AI OCR for typed/handwritten documents
- OpenCV/Pillow for preprocessing
- PyTorch for future custom handwriting/math models
- SymPy/calculation services for deterministic math validation

### Data
- PostgreSQL / Cloud SQL
- pgvector for optional rubric/reference retrieval
- Google Cloud Storage for original submissions and rendered pages
- Redis for short-lived job state/cache if required

### Runtime
- Docker
- Cloud Run
- Pub/Sub for asynchronous processing
- Firebase/Identity Platform or existing Polaris identity for authentication

## 3. Logical Flow
Student/LMS
→ Submission API
→ Object Storage
→ Pub/Sub
→ Document Processor
→ OCR/Layout
→ Question Segmentation
→ Evaluation Orchestrator
→ Deterministic Validators
→ AI Rubric Evaluator
→ Confidence/Policy Engine
→ Evaluation DB
→ Mentor Review UI
→ Final Grade
→ LMS

## 4. AI Evaluation Pipeline
1. Load assignment version.
2. Load rubric and expected answer.
3. Retrieve relevant reference material if configured.
4. Read question/answer evidence.
5. Run deterministic checks.
6. Ask model for rubric criterion assessment.
7. Aggregate criterion marks.
8. Calculate confidence.
9. Apply escalation policy.
10. Persist immutable evaluation result.
11. Present to mentor.

## 5. Model Routing
- Objective: deterministic, no LLM.
- Simple text: lower-cost model.
- Complex math/Data Science: stronger model.
- Low-confidence: stronger model or human review.
- Repeated rubric/reference content: caching where beneficial.

## 6. Confidence
Confidence must not be a fabricated probability. It should be an evaluation signal derived from factors such as:
- OCR quality;
- answer completeness;
- rubric coverage;
- deterministic validation agreement;
- model self-consistency/secondary check;
- ambiguity flags.

## 7. Security
- RBAC.
- Per-course authorization.
- Signed/private object URLs.
- Encryption at rest/in transit.
- Secrets in Secret Manager.
- Audit logs.
- Retention policy.
- Malware scanning.
- PII minimization.

## 8. Reliability
- Idempotency key per submission.
- Pub/Sub retry/dead-letter topic.
- Evaluation state machine.
- Partial failure recovery.
- Human fallback.

## 9. Observability
Metrics:
- submissions/hour;
- queue latency;
- OCR latency;
- AI latency;
- evaluation failure rate;
- AI score override rate;
- model token usage;
- cost/submission.

Logs must include correlation_id, assignment_id, submission_id and evaluation_version but avoid storing unnecessary student content in logs.
