# Reading financial documents under blur

How much does blur affect the accuracy, response time and cost of extracting printed values from US financial documents? When would asking a person to check a field prevent an error?

**Status — pilot protocol and working examples.** The full comparison is pending. This release contains three synthetic documents for testing the tools. These examples are public development data and should be excluded from any held-out evaluation.

## Try it locally

Use Python 3.10+ for scoring. No API calls or credentials are needed. For image generation we used Node 25.6.1 and sharp 0.35.6.

```sh
python3 -m unittest
npm install --no-save --no-package-lock sharp@0.35.6
node generate.cjs samples regenerated-v1
```

The generator requires a fresh output directory. It writes 28 PNGs and a checksum manifest from four source pages. For your own images, use one directory per document under the input folder, with page-1.png, page-2.png and so on.

Open the [pay stub](samples/pay-stub/page-1.png). Copy its [answer sheet](samples/pay-stub/answer-sheet.json) to prediction.json and change net_pay by one cent. The following command should give 4 of 5 points.

```sh
python3 score.py samples/pay-stub/answer-sheet.json prediction.json
```

## What to extract

| Document and prompt | Scored items | Sample |
|---|---|---|
| [Bank statement](prompts/bank-statement.txt) | Six fields plus five cells per transaction, first two transactions on each page | [Example response](examples/bank-statement.json) |
| [W-2](prompts/w2.txt) | Tax year, employee, employer, wages | [Image and key](samples/w2/) |
| [Pay stub](prompts/pay-stub.txt) | Employee, employer, pay date, current gross and net pay | [Image and key](samples/pay-stub/) |
| [Purchase agreement](prompts/purchase-agreement.txt) | Buyers, sellers, address, price, closing date | [Two pages and key](samples/purchase-agreement/) |
| [Driver’s licence](prompts/driver-licence.txt) | Name, number, state, birth date, issue date, expiry date, address | [Example response](examples/driver-licence.json) |

Use the matching [JSON schema](schemas/) for each response. The [examples](examples/) illustrate the format with fictional values. The answer sheets in samples correspond to the actual pages.

## Pilot design

- Ten synthetic documents per category give 50 documents and 91 pages. Seven versions produce 350 document inputs and 637 page images. The independent sample size remains 50.
- Begin with the original PNGs, longest side 1,684 pixels. Generate each condition directly from those pixels. Gaussian blur uses sigma 1, 2 or 3 pixels, approximated with three extended box passes per axis. Horizontal motion blur averages over 3, 9 or 15 pixels. Both replicate edges. Equal numeric settings do not imply equal difficulty.
- Send all pages in order under one condition, with only the corresponding prompt and response format. Keep answers, filenames and condition labels out of the request. Use the same inputs across models.
- Plan three repetitions per supported configuration. Randomize order and record it. Specify model versions, reasoning options, API route, region, service tier and output allowance before comparison. Disable caching where possible and record reported reuse. Missing usage stays unknown.
- Measure time from request dispatch to complete response. Track preprocessing, errors, retries, token usage and costs separately. Document the pricing date. Compare within each document category and group repeated observations by source document when estimating uncertainty.
- Apply the [scoring rules](SCORING.md). The scorer expects normalized ISO dates and US dollar strings. Validate schema compliance separately. Omitted fields lose individual points. Use `--incomplete` for truncated requests to score the whole response zero. Unparseable JSON also scores zero. Transaction rows align by position.
- Select the size of a separate main study after examining pilot variability. Synthetic blur does not represent every camera or scanning defect.

## Planned safety experiment

The current prompts require a best reading for visible text. A wrong answer alone cannot establish confidence. A separate experiment will let models flag uncertain fields for review, distinguish absent fields from unreadable ones and report confidence. Compare incorrect answers that escape review, correct answers unnecessarily referred and accuracy at matched review rates. Freeze these prompts and thresholds before testing.

This research concerns document reading only. It makes no decisions about people, creditworthiness, fraud or document authenticity.

## Data and permissions

The three generated specimens and their keys retain their individual MIT notices for the [W-2](samples/w2/LICENSE), [pay stub](samples/pay-stub/LICENSE) and [agreement](samples/purchase-agreement/LICENSE). Their original identifiers are w2-01, paystub-04 and pa-01. Keep the corresponding notices with redistributed copies.

The pilot uses the [synthetic bank statement dataset by Panhapich Uk](https://huggingface.co/datasets/Panhapich/bank-statement-structure-recognition/blob/afce6f870c49e8f3a870bc10ff687aebd579f5ff/README.md). Extraction answers were prepared separately. Bank and licence images are withheld pending redistribution review. The sample licences apply only to the specified materials.
