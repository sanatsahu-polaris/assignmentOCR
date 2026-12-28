# LLD — Polaris AI Assignment Evaluation Platform

## 1. Core Entities
### Assignment
- id
- course_id
- title
- subject
- version
- status
- created_by

### Question
- id
- assignment_id
- sequence
- text
- max_marks
- question_type
- expected_answer
- evaluation_strategy

### Rubric
- id
- question_id
- version
- criteria[]
- partial_credit_rules
- strictness

### Submission
- id
- student_id
- assignment_id
- file_uri
- file_hash
- status
- submitted_at

### ExtractedAnswer
- id
- submission_id
- question_id
- text
- page_number
- bounding_boxes
- ocr_confidence

### Evaluation
- id
- submission_id
- question_id
- rubric_version
- model
- prompt_version
- suggested_marks
- confidence_signal
- status
- evidence
- feedback

### EvaluationCriterion
- id
- evaluation_id
- rubric_criterion_id
- awarded_marks
- max_marks
- evidence
- rationale

### MentorReview
- id
- evaluation_id
- original_marks
- final_marks
- edited_feedback
- reviewer_id
- override_reason
- reviewed_at

## 2. Evaluation State Machine
UPLOADED
→ OCR_PENDING
→ OCR_COMPLETE
→ SEGMENTATION_PENDING
→ READY_FOR_EVALUATION
→ EVALUATING
→ EVALUATED
→ NEEDS_REVIEW
→ APPROVED
→ PUBLISHED

Failure states:
OCR_FAILED
EVALUATION_FAILED
INTEGRATION_FAILED

## 3. API Endpoints
POST /assignments
POST /assignments/{id}/questions
POST /assignments/{id}/rubric
POST /submissions
GET /submissions/{id}/status
POST /submissions/{id}/evaluate
POST /assignments/{id}/batch-evaluate
GET /evaluations/{id}
PATCH /evaluations/{id}/review
POST /evaluations/{id}/reevaluate
POST /assignments/{id}/publish
GET /analytics/assignments/{id}

## 4. Evaluation Contract
Input:
- question
- student_answer
- max_marks
- rubric
- expected_answer
- allowed_variations
- deterministic_validation_results

Output JSON:
{
  "marks": 0,
  "max_marks": 10,
  "criteria": [
    {
      "criterion_id": "C1",
      "marks": 2,
      "evidence": "..."
    }
  ],
  "feedback": "...",
  "flags": ["LOW_OCR_QUALITY"],
  "confidence_factors": {
    "ocr": 0.0,
    "rubric_coverage": 0.0,
    "deterministic_agreement": 0.0
  }
}

## 5. Prompt Design
System prompt:
- grade only against supplied rubric;
- do not invent missing evidence;
- distinguish method and final-answer errors;
- award only available marks;
- return strict JSON;
- flag ambiguity.

Assignment prompt:
- question;
- expected solution;
- rubric;
- student answer;
- deterministic checks;
- marking policy.

## 6. Math Strategy
Do not rely solely on LLM arithmetic.
Pipeline:
OCR → expression normalization → SymPy/calculator validation → LLM reasoning assessment → score aggregation.

## 7. Data Science Strategy
For notebooks:
- parse cells;
- execute trusted code in sandbox;
- compare outputs;
- inspect methodology;
- evaluate explanation against rubric.

Never execute untrusted student code in the main API process.

## 8. Idempotency
submission_hash + assignment_version + evaluation_version should prevent duplicate grading.

## 9. Database Indexes
- submissions(assignment_id, status)
- submissions(student_id, assignment_id)
- evaluations(submission_id, question_id)
- mentor_reviews(reviewer_id, reviewed_at)
- audit_events(entity_id, created_at)

## 10. Audit
Store:
- model name/version;
- prompt version;
- rubric version;
- input hash;
- output JSON;
- mentor changes.
