# Polaris AI Assignment Evaluation Platform — Requirements Document

## 1. Purpose
Build an AI-assisted assignment evaluation platform that reduces mentor time spent manually checking assignments across Mathematics, Data Science, Python, Statistics, AI/ML and other Polaris subjects.

The system should **assist and accelerate grading, not blindly replace mentor judgment**. Every AI-generated score must be traceable to the rubric/evidence and allow mentor review, correction and override.

## 2. Problem
Mentors currently spend significant time:
- opening individual submissions;
- reading handwritten/typed answers;
- checking calculations, reasoning and code;
- comparing answers with expected solutions/rubrics;
- assigning marks;
- writing repetitive feedback;
- handling rechecks and disputes.

## 3. Goals
1. Reduce average mentor grading time by 60–80% for eligible assignments.
2. Produce rubric-grounded suggested marks and feedback.
3. Support typed PDFs, scanned PDFs, images and handwritten work.
4. Support objective, subjective, mathematical and code-based questions.
5. Provide confidence and evidence for every AI score.
6. Keep mentors as final decision makers.
7. Maintain a complete audit trail of AI and human changes.
8. Integrate with the Polaris LMS/assessment workflow.

## 4. Non-goals for MVP
- Fully autonomous high-stakes grading without mentor review.
- Proctoring.
- Student plagiarism detection as the primary capability.
- Training a foundation model from scratch.
- Replacing coding judges for programming assignments; existing sandbox/code-evaluation systems can remain authoritative.

## 5. Actors
- Student
- Mentor
- Academic/Program Admin
- Platform Admin
- AI Evaluation Service

## 6. Assignment Types
| Type | MVP | Evaluation |
|---|---|---|
| MCQ/objective | Yes | deterministic |
| Short text | Yes | rubric + LLM |
| Long-form theory | Yes | rubric + evidence |
| Mathematics | Yes | OCR + symbolic/numeric validation + LLM reasoning check |
| Statistics/Data Science | Yes | answer + calculations + charts + methodology |
| Python/code | Phase 2 | sandbox tests + static checks + AI explanation |
| Jupyter notebook | Phase 2 | notebook parsing + execution + rubric |
| Images/diagrams | Phase 2 | multimodal evaluation |
| Viva/oral | Phase 3 | speech transcription + rubric |

## 7. Functional Requirements
### FR-01 Assignment configuration
Mentor can create/import an assignment with:
- questions;
- maximum marks;
- expected answer/solution;
- rubric;
- marking rules;
- partial-credit rules;
- acceptable alternative answers;
- feedback guidance;
- subject/topic metadata.

### FR-02 Submission ingestion
Student submission can be received from LMS or uploaded manually.
Supported formats: PDF, PNG/JPG, DOCX and supported notebook/code formats in later phases.

### FR-03 Document processing
System shall:
- virus/malware scan uploads;
- store original submission immutably;
- perform OCR;
- preserve page/question coordinates where possible;
- identify handwritten vs typed content;
- segment answers by question.

### FR-04 AI evaluation
For each question, generate:
- suggested marks;
- maximum marks;
- confidence;
- reasoning/evidence;
- rubric criteria matched;
- missing/incorrect elements;
- student-facing feedback;
- flags requiring mentor review.

### FR-05 Mathematical evaluation
Where applicable:
- extract expressions;
- normalize notation;
- compare final answer;
- verify intermediate steps;
- use deterministic calculation/symbolic validation where feasible;
- distinguish final-answer errors from method errors.

### FR-06 Data Science evaluation
Evaluate:
- data understanding;
- methodology;
- calculations;
- model choice;
- interpretation;
- charts/tables;
- conclusions;
- code outputs where available.

### FR-07 Mentor review
Mentor can:
- accept score;
- edit score;
- edit feedback;
- accept/reject individual rubric criteria;
- add comments;
- mark AI result as incorrect;
- request re-evaluation;
- compare original submission with AI evidence.

### FR-08 Batch grading
Mentor can trigger evaluation for an entire assignment and see:
- completed;
- processing;
- failed;
- needs review;
- low-confidence;
- manually overridden.

### FR-09 Analytics
Track:
- grading time;
- AI acceptance rate;
- mentor override rate;
- score deviation;
- OCR confidence;
- AI confidence;
- processing latency;
- cost per submission.

### FR-10 Audit
Record:
- assignment version;
- rubric version;
- AI model/version;
- prompt/template version;
- input artifact;
- generated score;
- mentor edits;
- timestamps.

## 8. Non-functional Requirements
- Availability: 99.5% MVP target.
- Async processing for large batches.
- Typical submission feedback available within 2–5 minutes after processing.
- Encryption in transit and at rest.
- RBAC.
- Tenant/course isolation.
- Idempotent processing.
- Retryable AI jobs.
- Observability and cost monitoring.
- Human override must always be available.

## 9. Success Metrics
- Median mentor grading time/submission.
- % submissions requiring full manual grading.
- AI-to-final score deviation.
- % AI scores accepted without score change.
- % AI evaluations escalated due to low confidence.
- Mentor satisfaction.
- Cost per evaluated submission.
- Student recheck rate.

## 10. Acceptance Criteria
MVP is accepted when a mentor can configure a rubric, receive student submissions, run batch AI evaluation, review question-level suggested marks/evidence, modify scores, publish final marks and view an audit trail.
