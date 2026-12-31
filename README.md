# Reading financial documents under blur

How does image blur affect the accuracy, response time and cost of extracting printed information from US financial documents?

**[v0.4 · Nine-model pilot](RESULTS.md)** · [Methodology](METHODOLOGY.md) · [Primary CSV](results/medium.csv) · [Vertex AI supplement](results/vertex-ai/)

Four OpenAI models and five Gemini models read the same 50 synthetic documents at Medium reasoning. The comparison covers 9,450 requests. The Google runs in the primary tables all used the Gemini Developer API.

## Overall field accuracy

**GPT-6.2 Sol had the highest average in the primary pilot (95.34%).** Each document type contributes 20% to this average, with equal weight for all seven image conditions. Pooling all fields gives bank statements about half the weight because they contain more scored values. Both measures count failed attempts as zero.

| Model | Equal weight per document type | All fields pooled | Correct fields out of 8,862 |
|---|---:|---:|---:|
| GPT-6.2 Sol | 95.34% | 91.21% | 8,083 |
| GPT-6.3 Astra | 94.49% | 89.12% | 7,898 |
| Gemini Helium | 94.44% | 90.37% | 8,009 |
| Gemini 3.8 Flash | 93.90% | 90.79% | 8,046 |
| Gemini 4 Carbon | 93.51% | 88.66% | 7,857 |
| Gemini 4 Neon | 92.29% | 86.93% | 7,704 |
| Gemini 3.5 Flash-Lite | 90.45% | 84.88% | 7,522 |
| GPT-6.1 Terra | 89.96% | 82.01% | 7,268 |
| GPT-6 Luna | 76.75% | 70.66% | 6,262 |

**Separate Vertex AI runs.** Gemini 4 Argon averaged **96.05%** and correctly extracted **8,295 of 8,862 fields (93.60%)**. It ran through a different Google API. See the [three Vertex AI summaries](results/vertex-ai/#overall-field-accuracy) and [how we calculated both percentages](METHODOLOGY.md#overall-field-accuracy).

## Results by document type

**Which documents were hardest to read?** Under 9-pixel horizontal motion blur, the nine models scored between 21.86% and 80.82% on bank statements. Eight scored 100% on driver’s licences under that same setting. The tasks differ in text size, layout and number of requested fields. These results describe ten documents of each type.

This repository contains the prompts, response schemas, scoring code, blur generator and [one complete pilot sample per document type](samples/). The examples are development data. Exclude them from held-out evaluations.

## Research progress

| Date | Milestone |
|---|---|
| 19 Dec 2026 | Prepared 50 synthetic documents and their reference answers. Generated seven image conditions for each document. |
| 24 Dec 2026 | [Checked the prompts on 24 clear documents](PROMPT_TEST.md). Two bank statements exposed different errors. |
| 26 Dec 2026 | Published the [updated methodology](#pilot-design) and [scoring rules](SCORING.md) before running the full pilot. |
| 28 Dec 2026 | Completed the [OpenAI pilot](OPENAI.md) with 6,300 requests. The report separates document types, image conditions and reasoning settings. |
| 31 Dec 2026 | Added five Gemini models and retained the four OpenAI Medium runs. Reported three Vertex AI runs separately. |

**Next planned comparison** — Claude models through Amazon Bedrock on the same pilot inputs.

[Version history](CHANGELOG.md)

## Try it locally

Use Python 3.10+ for scoring. No API calls or credentials are needed. For image generation we used Node 25.6.1 and sharp 0.35.6.

```sh
python3 -m unittest
npm install --no-save --no-package-lock sharp@0.35.6
node generate.cjs samples regenerated-v1
```

The generator requires a fresh output directory. It writes 49 PNGs and a checksum manifest from seven source images. For your own images, use one directory per document under the input folder, with page-1.png, page-2.png and so on.

Open the [pay stub](samples/pay-stub/page-1.png). Copy its [answer sheet](samples/pay-stub/answer-sheet.json) to prediction.json and change net_pay by one cent. The following command should give 4 of 5 points.

```sh
python3 score.py samples/pay-stub/answer-sheet.json prediction.json
```

## What to extract

| Document and prompt | Scored items | Sample |
|---|---|---|
| [Bank statement](prompts/bank-statement.txt) | Six fields plus six cells per transaction, up to two transactions per page | [Image and key](samples/bank-statement/) |
| [W-2](prompts/w2.txt) | Tax year, employee, employer, wages | [Image and key](samples/w2/) |
| [Pay stub](prompts/pay-stub.txt) | Employee, employer, pay date, current gross and net pay | [Image and key](samples/pay-stub/) |
| [Purchase agreement](prompts/purchase-agreement.txt) | Buyers, sellers, address, price, closing date | [Two pages and key](samples/purchase-agreement/) |
| [Driver’s licence](prompts/driver-licence.txt) | Name, number, state, birth date, issue date, expiry date, address | [Front, back and key](samples/driver-licence/) |

Use the matching [JSON schema](schemas/) for each response. The [examples](examples/) illustrate the format with fictional values. The answer sheets in samples correspond to the actual pages.

### Reading a transaction

Use the printed column heading. For a withdrawal of $150, two layouts produce different answers.

| Printed column and value | `amount` | `debit` | `credit` |
|---|---|---|---|
| Amount shows −150.00 | `"-150.00"` | `null` | `null` |
| Debit shows 150.00 | `null` | `"150.00"` | `null` |

Keep the original sign and column. Score printed values separately from blank cells so a layout with more empty cells cannot inflate reading accuracy.

## Pilot design

- Use ten documents per type, 91 pages in total. One original and six blurred versions give 350 inputs and 637 page images.
- Submit every page of a document together. Repeat each input three times per model, giving 1,050 attempts. The nine-model comparison uses Medium reasoning throughout.
- Compare accuracy, time, cost and failures within each document type and blur condition. Count incomplete responses as zero. Score blank bank cells separately.
- See the [methodology](METHODOLOGY.md) for exact model IDs, generation settings, API differences, pricing and limitations. The [v0.3 report](OPENAI.md) retains the Off runs for Luna and Terra.

## Possible follow-up on human review

The current prompts require a best reading for visible text. A wrong answer alone cannot establish confidence. A separate experiment could let models flag uncertain fields for review, distinguish absent fields from unreadable ones and report confidence. Compare incorrect answers that escape review, correct answers unnecessarily referred and accuracy at matched review rates. Freeze these prompts and thresholds before testing.

This research concerns document reading only. It makes no decisions about people, creditworthiness, fraud or document authenticity.

## Data and permissions

The five synthetic samples below are original pilot inputs with their scored answer sheets. Keep the applicable MIT notices with redistributed copies.

- **Bank statement 016** comes from [Panhapich Uk’s Synthetic Bank Statement Table Structure Dataset](https://huggingface.co/datasets/Panhapich/bank-statement-structure-recognition/blob/afce6f870c49e8f3a870bc10ff687aebd579f5ff/README.md). We preserved the original [image](samples/bank-statement/page-1.png) and prepared the [v2 answer sheet](samples/bank-statement/answer-sheet.json) separately. [Source and MIT notice](samples/bank-statement/LICENSE)
- **Driver’s licence DL-03** is a fictional Texas research sample with an AI-generated portrait. Both sides are marked “NOT VALID ID”. Submit the [front](samples/driver-licence/page-1.png) and [back](samples/driver-licence/page-2.png) together in that order and score one response against the [answer sheet](samples/driver-licence/answer-sheet.json). [MIT notice](samples/driver-licence/LICENSE)
- **W-2 w2-01, pay stub paystub-04 and purchase agreement pa-01** were generated for this study. Their images and keys have individual MIT notices for the [W-2](samples/w2/LICENSE), [pay stub](samples/pay-stub/LICENSE) and [agreement](samples/purchase-agreement/LICENSE).

These notices apply only to the specified materials.
