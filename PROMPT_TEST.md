# Prompt check on clear document images

On 24 December 2026, we checked whether one model could follow the five extraction prompts before introducing blur. We kept the prompts unchanged after the check.

## What we tested

- 24 synthetic documents, 42 clear page images. We selected 21 pilot documents and three additional examples to exercise different layouts and field ambiguities. All are development data.
- One direct OpenAI Responses API request per document, with all pages in order. Each licence included both sides. No answer sheets were provided to the model.
- GPT-6 Luna (`gpt-6-luna`), Standard tier, reasoning off, high image detail, strict JSON output, 4,096 output token limit. Explicit caching with no breakpoints. No retries.
- All 24 responses passed schema validation. The API reported zero reasoning tokens, cache reads and cache writes.

## Findings

| Document type | Documents without errors | Correct reference checks |
|---|---:|---|
| Bank statements | 4/6 | 93/94 printed values and 31/32 blanks |
| Purchase agreements | 5/5 | 25/25 fields |
| W-2s | 4/4 | 16/16 fields |
| Pay stubs | 4/4 | 20/20 fields |
| Driver’s licences | 5/5 | 35/35 fields |

**22 of 24 documents had no detected errors.** This small, deliberately selected set cannot establish general accuracy, performance under blur or a ranking of models.

### What the field scores missed

- **Wrong column.** On the second page of statement 007, the model missed a printed credit and filled a blank debit cell on the second transaction. A second local OCR check confirmed the credit column. We recorded one printed-value error and one blank-cell error.
- **Extra row.** On BS-12 the first two transactions matched, but the model returned a third. It passed the individual field checks and failed the row limit.

We retained the first two transactions per page across all sections combined. Taking two from every section would make the requested output longer on pages with more tables, complicating speed and cost comparisons. The trade-off is that later sections may go untested.

Mean request time was 2.14 seconds including network time, excluding image encoding and scoring. Total usage was 109,939 input and 2,446 output tokens. Estimated token cost was $0.0122 at the run's Standard rates of $0.10 per million input tokens and $0.50 per million output tokens. This was a usage estimate, not a reconciled bill.

## Reproduction limits

The public examples support local tests of the [scorer](score.py). The complete development set and raw responses are not in this release. The run retained mismatch locations and counts, so the exact incorrect debit value and extra row contents are unavailable. No new model requests were made to prepare this report.

Separately, the scorer passed 1,931 offline checks using 53 reference documents, including deliberate errors, missing fields, malformed responses and comparisons with earlier transcriptions. Those checks test software behavior. Run `python3 -m unittest` for the smaller suite bundled here.
