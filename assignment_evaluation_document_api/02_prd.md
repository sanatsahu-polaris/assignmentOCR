# PRD — Polaris AI Assignment Evaluation Platform

## Product Vision
Create an AI-powered grading copilot inside Polaris LMS that turns assignment checking from a repetitive manual task into a fast mentor-review workflow.

## Primary User Story
As a Polaris mentor, I want the system to evaluate student assignments against my rubric and suggest marks with evidence, so that I spend my time validating learning rather than manually performing repetitive checks.

## MVP Scope
1. Assignment/rubric setup.
2. Student submission ingestion.
3. PDF/image OCR.
4. Question/answer segmentation.
5. AI rubric-based evaluation.
6. Question-level marks and feedback.
7. Confidence and evidence.
8. Mentor review/override.
9. Batch processing.
10. Audit and analytics.

## Product Principles
- Mentor remains accountable for final marks.
- Evidence before score.
- Deterministic checks before probabilistic AI.
- Low-confidence cases go to humans.
- Reproducible grading.
- Assignment-specific rubrics are first-class objects.
- Cost-aware model routing.

## Epic 1 — Assignment Setup
Stories:
- Create assignment.
- Add questions and marks.
- Define rubric criteria.
- Add expected solutions.
- Define partial-credit rules.
- Version the rubric.

## Epic 2 — Submission Processing
Stories:
- Receive LMS submission.
- Upload PDF/image.
- Validate file.
- OCR content.
- Segment answers.
- Show processing status.

## Epic 3 — AI Evaluation
Stories:
- Evaluate objective answers deterministically.
- Evaluate text answers using rubric.
- Evaluate math with OCR + calculator/symbolic checks + LLM.
- Evaluate Data Science answers using rubric and evidence.
- Generate confidence.

## Epic 4 — Mentor Review
Stories:
- Open AI grading workspace.
- See original page alongside extracted answer.
- See rubric criterion evidence.
- Accept/edit score.
- Edit feedback.
- Re-run a question.
- Override AI.

## Epic 5 — Publishing
Stories:
- Publish final marks.
- Push marks/feedback to LMS.
- Notify student.
- Lock published grade.
- Support authorized recheck.

## Epic 6 — Analytics
Dashboard:
- submissions evaluated;
- average processing time;
- mentor minutes saved;
- acceptance/override rate;
- score deviation;
- cost;
- subject/assignment trends.

## Release Plan
### Release 0 — POC
Math + short text + PDF/image.
### Release 1 — MVP
Math + Data Science + theory; mentor review; LMS integration.
### Release 2
Python/code/notebooks; richer analytics.
### Release 3
Multimodal diagrams, charts and oral/viva evaluation.

## Risks
- Handwriting OCR errors.
- AI grading inconsistency.
- Ambiguous rubrics.
- Student privacy.
- Prompt/model changes.
- Cost spikes.
- Mentor distrust.

## Product Guardrails
No score is automatically published for assignments configured as “mandatory human review”. Low-confidence evaluations must be routed to mentor review.
