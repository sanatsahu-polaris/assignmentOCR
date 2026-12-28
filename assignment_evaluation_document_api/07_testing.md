# Testing Strategy — Polaris AI Assignment Evaluation Platform

## 1. Test Pyramid
- Unit tests.
- API/component tests.
- Integration tests.
- End-to-end tests.
- AI evaluation tests.
- Security tests.
- Performance/load tests.
- Human acceptance testing.

## 2. Functional Test Scenarios
### Submission
- valid PDF uploads;
- invalid file rejected;
- oversized file rejected;
- duplicate submission detected;
- corrupted PDF handled.

### OCR
- typed text;
- clear handwriting;
- poor handwriting;
- rotated pages;
- mixed typed/handwritten;
- mathematical notation;
- tables;
- charts.

### Evaluation
- correct answer gets full marks;
- partially correct answer receives partial marks;
- incorrect answer receives zero/appropriate marks;
- alternative valid answer is accepted;
- ambiguous answer is flagged;
- score never exceeds maximum.

### Mentor Review
- accept AI score;
- edit score;
- edit feedback;
- override with reason;
- re-evaluate;
- publish;
- prevent unauthorized edits.

## 3. AI Quality Tests
Build a golden set with mentor-approved scores.

Metrics:
- Mean Absolute Error (MAE) on marks.
- Exact score agreement.
- Within-1-mark agreement.
- Rubric criterion agreement.
- False high-score rate.
- Low-confidence recall.
- Mentor override rate.

Example acceptance targets for MVP:
- ≥90% within 1 mark for objective/simple questions.
- ≥80% within 1 mark for subjective questions.
- 100% of evaluations above maximum prevented.
- 100% of low-quality/OCR-critical cases flagged according to policy.

Targets must be calibrated using real Polaris data before production sign-off.

## 4. Adversarial Tests
- prompt injection inside student submission;
- instructions embedded in PDFs;
- malicious text asking evaluator to change marks;
- misleading reference answers;
- empty pages;
- duplicated answers;
- intentionally ambiguous notation.

Student content must always be treated as untrusted data, not evaluator instructions.

## 5. Security Tests
- RBAC bypass;
- IDOR;
- signed URL abuse;
- upload malware;
- SQL injection;
- XSS;
- SSRF;
- secrets exposure;
- tenant isolation.

## 6. Performance
Load test:
- 100/500/1,000 concurrent submissions;
- batch assignment of 5,000 submissions;
- queue recovery after worker failure.

## 7. Human Acceptance
Mentors evaluate:
- correctness;
- evidence quality;
- feedback usefulness;
- time saved;
- trust;
- ease of override.

## 8. Regression
Every model, OCR processor, prompt or rubric-engine change must run the golden dataset before release.
