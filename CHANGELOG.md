# Version history

## v0.4 — 31 December 2026

- Compared [nine models at Medium reasoning](RESULTS.md) on the same 350 inputs. The [315 aggregate rows](results/medium.csv) include 4,200 OpenAI attempts from v0.3 and 5,250 new Gemini Developer API attempts.
- Published [methods and pricing](METHODOLOGY.md), including 116 output cutoffs, four delivery failures and incomplete cost coverage. Kept prompts, documents, blur settings and scoring unchanged.
- Separated [3,150 Vertex AI attempts](results/vertex-ai/) from the primary comparison. Preserved the [v0.3 report](OPENAI.md) and [OpenAI data](results/openai.csv).

## v0.3 — 28 December 2026

- Published the [OpenAI pilot report](OPENAI.md) and [210 aggregate comparisons](results/openai.csv) from 6,300 requests. Each comparison covers ten documents and three repetitions.
- Reported printed-value accuracy, bank statement blank checks, response time, usage and estimated cost by document type, image condition, model and reasoning setting.
- Retained both truncated responses in the results. The [v0.2 protocol](https://github.com/shoryavj/financial-document-benchmark/tree/fc31988aac23ac24aa55c08377ee1456bcfd25b0), prompts, schemas and scoring rules are unchanged.

## v0.2 — 26 December 2026

- Added a required, nullable `amount` key to bank transaction rows. For existing debit and credit layouts, add `"amount": null` to each reference row. For single Amount columns, preserve the printed string and sign in `amount`.
- The bank scorer now reports printed values in `correct` and `total`, and absent values in `blank_correct` and `blank_total`. It counts missing and extra rows separately. Other document types retain their existing denominators.
- Specified given, middle and family name order for licences, preserving initials and hyphens.
- Recorded Off and Medium reasoning where supported, three repetitions, and the [clear-image prompt check](PROMPT_TEST.md). The full pilot was pending at this release.

## Initial public version — 26 December 2026

- Published the [initial protocol](https://github.com/shoryavj/financial-document-benchmark/tree/71ad0ae7bfdaf8c908347b7ca1dcd8e839ffbdea), three synthetic examples, scoring and image generation tools.
