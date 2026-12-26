# Version history

## v0.2 — 26 December 2026

- Added a required, nullable `amount` key to bank transaction rows. For existing debit and credit layouts, add `"amount": null` to each reference row. For single Amount columns, preserve the printed string and sign in `amount`.
- The bank scorer now reports printed values in `correct` and `total`, and absent values in `blank_correct` and `blank_total`. It counts missing and extra rows separately. Other document types retain their existing denominators.
- Specified given, middle and family name order for licences, preserving initials and hyphens.
- Recorded Off and Medium reasoning where supported, three repetitions, and the [clear-image prompt check](PROMPT_TEST.md). The full pilot remains pending.

## Initial public version — 26 December 2026

- Published the [initial protocol](https://github.com/shoryavj/financial-document-benchmark/tree/71ad0ae7bfdaf8c908347b7ca1dcd8e839ffbdea), three synthetic examples, scoring and image generation tools.
