# Reading financial documents under blur

How does image blur affect the accuracy, response time and cost of extracting printed information from US financial documents?

**[v0.3 · OpenAI pilot results](RESULTS.md)** · [Download the aggregate data](results/openai.csv)

We compared four models on 50 synthetic documents under seven image conditions. At Medium reasoning, all four read every requested field on the original W-2s, pay stubs and purchase agreements correctly. With 15-pixel motion blur, purchase agreement accuracy ranged from 4% to 82%. Each category contains ten documents, so these are preliminary results.

This repository contains the prompts, response schemas, scoring code, blur generator and [one complete pilot sample per document type](samples/). The examples are development data. Exclude them from held-out evaluations.

## Research progress

| Date | Milestone |
|---|---|
| 19 Dec 2026 | Prepared 50 synthetic documents and their reference answers. Generated seven image conditions for each document. |
| 24 Dec 2026 | [Checked the prompts on 24 clear documents](PROMPT_TEST.md). Two bank statements exposed different errors. |
| 26 Dec 2026 | Published the [updated methodology](#pilot-design) and [scoring rules](SCORING.md) before running the full pilot. |
| 28 Dec 2026 | Completed the [OpenAI pilot](RESULTS.md) with 6,300 requests. The report separates document types, image conditions and reasoning settings. |

**Next** — extend the comparison to other providers using the same inputs. [Version history](CHANGELOG.md)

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

- Ten synthetic documents per category give 50 documents and 91 pages. Seven versions produce 350 document inputs and 637 page images. The independent sample size remains 50.
- Begin with the original PNGs, longest side 1,684 pixels. Generate each condition directly from those pixels. Gaussian blur uses sigma 1, 2 or 3 pixels, approximated with three extended box passes per axis. Horizontal motion blur averages over 3, 9 or 15 pixels. Both replicate edges. Equal numeric settings do not imply equal difficulty.
- Send all pages in order under one condition, with only the corresponding prompt and response format. Keep answers, filenames and condition labels out of the request. Use the same inputs across models.
- Use Off and Medium reasoning where supported. Run each input three times per supported setting, giving 1,050 requests per setting per model. Compare models at shared settings and report unsupported settings separately. Randomize order and record it. Specify model versions, reasoning options, API route, region, service tier and output allowance before comparison. Disable caching where possible and record reported reuse. Missing usage stays unknown.
- Measure time from request dispatch to complete response. Track preprocessing, errors, retries, token usage and costs separately. Document the pricing date. Compare within each document category and group repeated observations by source document when estimating uncertainty.
- Apply the [scoring rules](SCORING.md). The scorer expects normalized ISO dates and US dollar strings. Validate schema compliance separately. Omitted fields lose individual points. Use `--incomplete` for truncated requests to score the whole response zero. Unparseable JSON also scores zero. Transaction rows align by position.
- Select the size of a separate main study after examining pilot variability. Synthetic blur does not represent every camera or scanning defect.

## Possible follow-up on human review

The current prompts require a best reading for visible text. A wrong answer alone cannot establish confidence. A separate experiment could let models flag uncertain fields for review, distinguish absent fields from unreadable ones and report confidence. Compare incorrect answers that escape review, correct answers unnecessarily referred and accuracy at matched review rates. Freeze these prompts and thresholds before testing.

This research concerns document reading only. It makes no decisions about people, creditworthiness, fraud or document authenticity.

## Data and permissions

The five synthetic samples below are original pilot inputs with their scored answer sheets. Keep the applicable MIT notices with redistributed copies.

- **Bank statement 016** comes from [Panhapich Uk’s Synthetic Bank Statement Table Structure Dataset](https://huggingface.co/datasets/Panhapich/bank-statement-structure-recognition/blob/afce6f870c49e8f3a870bc10ff687aebd579f5ff/README.md). We preserved the original [image](samples/bank-statement/page-1.png) and prepared the [v2 answer sheet](samples/bank-statement/answer-sheet.json) separately. [Source and MIT notice](samples/bank-statement/LICENSE)
- **Driver’s licence DL-03** is a fictional Texas research sample with an AI-generated portrait. Both sides are marked “NOT VALID ID”. Submit the [front](samples/driver-licence/page-1.png) and [back](samples/driver-licence/page-2.png) together in that order and score one response against the [answer sheet](samples/driver-licence/answer-sheet.json). [MIT notice](samples/driver-licence/LICENSE)
- **W-2 w2-01, pay stub paystub-04 and purchase agreement pa-01** were generated for this study. Their images and keys have individual MIT notices for the [W-2](samples/w2/LICENSE), [pay stub](samples/pay-stub/LICENSE) and [agreement](samples/purchase-agreement/LICENSE).

These notices apply only to the specified materials.
