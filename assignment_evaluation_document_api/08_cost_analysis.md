# Cost Analysis — Polaris AI Assignment Evaluation Platform

## 1. Assumptions for a planning model
Illustrative workload:
- 10,000 submissions/month.
- Average 4 pages/submission.
- 40,000 OCR pages/month.
- Average AI input: 8,000 tokens/submission.
- Average AI output: 1,000 tokens/submission.
- Batch/asynchronous processing.
- INR planning conversion: ₹85/USD; replace with actual finance conversion at approval time.

These are planning assumptions, not a forecast.

## 2. AI Model Cost
Using Gemini 2.5 Flash standard pricing as a reference:
- Input: $0.30 / 1M tokens.
- Output: $2.50 / 1M tokens.

At 10,000 submissions:
- Input = 80M tokens → ~$24.
- Output = 10M tokens → ~$25.
- Approximate model cost = ~$49/month before retries/secondary evaluations.

For batch/Flex pricing, the published price can be materially lower, so asynchronous grading should be considered where latency permits.

## 3. OCR Cost
Enterprise Document OCR is listed at $1.50 per 1,000 pages for the first 5M pages/month.

40,000 pages:
40 × $1.50 = ~$60/month.

## 4. Storage
40,000 pages/month may represent a few GB to tens of GB depending on scan quality.
Cloud Storage Standard starts around $0.02/GiB-month, with additional operation/network charges.

Storage is therefore unlikely to be the dominant MVP cost; retention and repeated processing matter more.

## 5. Compute
Cloud Run is pay-per-use and has a free tier. For MVP, use:
- FastAPI API service;
- lightweight worker;
- async Pub/Sub processing;
- optional GPU only for workloads that genuinely require custom ML.

Avoid always-on GPU infrastructure in MVP.

## 6. Database/Cache/Monitoring
Planning allowance:
- Cloud SQL/PostgreSQL: $50–150/month.
- Redis/cache: $0–50/month depending on deployment.
- Monitoring/logging/network: $25–100/month.

Actual pricing depends heavily on region, committed usage and existing Polaris infrastructure.

## 7. Illustrative Monthly Infrastructure Range
| Component | Planning range |
|---|---:|
| Gemini evaluation | $50–150 |
| OCR | $60–100 |
| Cloud Run/workers | $25–100 |
| Database | $50–150 |
| Storage | $5–30 |
| Queue/monitoring/network | $25–100 |
| **Estimated total** | **$215–630/month** |

This excludes engineering salaries, existing enterprise licenses and major custom-model training.

## 8. Cost per Submission
Illustrative AI+OCR variable cost:
~$0.01–$0.03/submission before infrastructure allocation and retries.

A production cost dashboard should calculate:
cost/submission = OCR + model input + model output + retries + compute + storage/network allocation.

## 9. Cost Optimization
1. Use deterministic grading for objective questions.
2. Use smaller/cheaper models for simple answers.
3. Route difficult cases to stronger models.
4. Batch asynchronous jobs.
5. Cache assignment/rubric context.
6. Avoid sending unnecessary pages/tokens.
7. Re-evaluate only changed questions.
8. Store OCR once and reuse it.
9. Track cost per assignment and subject.
10. Keep a hard monthly AI budget alert.

## 10. ROI Model
Let:
- N = submissions/month
- T = average mentor minutes before AI
- A = average mentor minutes after AI
- M = mentor loaded cost/minute

Monthly mentor time saved:
N × (T - A)

Monthly value saved:
N × (T - A) × M

ROI:
(monthly mentor value saved - platform operating cost) / platform operating cost

Example:
10,000 submissions × 8 minutes saved = 80,000 minutes = 1,333 mentor hours/month.

The actual ROI should use Polaris's measured grading time and mentor cost rather than assumed values.

## 11. Financial Decision Gate
Proceed beyond MVP when:
- measured grading time reduction is substantial;
- mentor score agreement meets agreed academic quality thresholds;
- override rate is acceptable;
- cost/submission is below the value of mentor time saved;
- no unacceptable fairness/security issues are identified.
