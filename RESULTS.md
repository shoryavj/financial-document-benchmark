# OpenAI pilot results · v0.3

[Study design](README.md#pilot-design) · [Scoring](SCORING.md) · [Aggregate CSV](results/openai.csv)

We tested 50 synthetic US documents from 26 to 28 December 2026 UTC. Each table compares the same ten documents under seven image conditions. Each entry covers **30 requests** across three repetitions. The six configurations produced 6,300 requests in total.

## What changed with blur?

- **Bank statements.** Sol and Astra each read 636 of 636 printed values on the originals at Medium. At Gaussian σ 3, Sol read 502 and Astra read 374. At 9 px motion blur, Astra read 452 and Sol read 440.
- **Purchase agreements.** At Medium, all four models read 150 of 150 fields on the originals. At 15 px motion blur, Luna read 6, Terra 75, Sol 119 and Astra 123.
- **Driver’s licences.** At Medium with 15 px motion blur, Sol read 209 of 210 fields. On bank statements under the same blur, it read 265 of 636 printed values. The field mix, text size and layouts differ, so this comparison cannot isolate the cause.

## How to read the tables

Accuracy is the percentage of expected printed values read correctly. The four left columns show **Medium** reasoning. The last two show **Off**. We tested Off only for Luna and Terra. Expand each section for timing and cost. The CSV provides counts and unrounded token charges.

[Bank statements](#bank-statements) · [W-2s](#w-2s) · [Pay stubs](#pay-stubs) · [Purchase agreements](#purchase-agreements) · [Driver’s licences](#drivers-licences)

## Bank statements

Each entry covers 180 header fields and 456 printed transaction cells. Statements with more selected rows contribute more cells. The 228 expected blanks are scored separately.

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 98.90% | 99.84% | 100.00% | 100.00% | 96.07% | 100.00% |
| Gaussian σ 1 | 99.69% | 100.00% | 100.00% | 100.00% | 97.01% | 99.69% |
| Gaussian σ 2 | 75.31% | 97.01% | 99.37% | 94.97% | 71.38% | 95.44% |
| Gaussian σ 3 | 11.95% | 23.74% | 78.93% | 58.81% | 11.79% | 19.03% |
| Motion 3 px | 98.74% | 100.00% | 100.00% | 100.00% | 98.11% | 100.00% |
| Motion 9 px | 21.86% | 41.67% | 69.18% | 71.07% | 21.54% | 33.65% |
| Motion 15 px | 9.43% | 17.61% | 41.67% | 35.85% | 8.18% | 13.05% |

<details>
<summary>Bank statement accuracy by field group</summary>

**Header fields**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 98.89% | 100.00% | 100.00% | 100.00% | 98.33% | 100.00% |
| Gaussian σ 1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 2 | 89.44% | 100.00% | 100.00% | 96.67% | 87.78% | 98.89% |
| Gaussian σ 3 | 41.67% | 50.56% | 91.11% | 84.44% | 40.56% | 47.78% |
| Motion 3 px | 98.33% | 100.00% | 100.00% | 100.00% | 98.33% | 100.00% |
| Motion 9 px | 46.67% | 56.11% | 79.44% | 85.56% | 50.00% | 53.33% |
| Motion 15 px | 33.33% | 50.00% | 66.67% | 65.56% | 28.89% | 41.11% |

**Printed transaction cells**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 98.90% | 99.78% | 100.00% | 100.00% | 95.18% | 100.00% |
| Gaussian σ 1 | 99.56% | 100.00% | 100.00% | 100.00% | 95.83% | 99.56% |
| Gaussian σ 2 | 69.74% | 95.83% | 99.12% | 94.30% | 64.91% | 94.08% |
| Gaussian σ 3 | 0.22% | 13.16% | 74.12% | 48.68% | 0.44% | 7.68% |
| Motion 3 px | 98.90% | 100.00% | 100.00% | 100.00% | 98.03% | 100.00% |
| Motion 9 px | 12.06% | 35.96% | 65.13% | 65.35% | 10.31% | 25.88% |
| Motion 15 px | 0.00% | 4.82% | 31.80% | 24.12% | 0.00% | 1.97% |

**Correctly preserved blanks**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 98.25% | 100.00% | 100.00% | 100.00% | 97.37% | 100.00% |
| Gaussian σ 1 | 99.12% | 100.00% | 100.00% | 100.00% | 96.93% | 100.00% |
| Gaussian σ 2 | 100.00% | 100.00% | 100.00% | 100.00% | 96.05% | 100.00% |
| Gaussian σ 3 | 98.68% | 100.00% | 100.00% | 100.00% | 82.89% | 100.00% |
| Motion 3 px | 98.25% | 100.00% | 100.00% | 100.00% | 96.93% | 100.00% |
| Motion 9 px | 91.67% | 100.00% | 100.00% | 100.00% | 82.02% | 100.00% |
| Motion 15 px | 98.25% | 100.00% | 100.00% | 100.00% | 75.44% | 100.00% |

</details>

<details>
<summary>Mean response time and estimated cost</summary>

**Mean seconds per request**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 3.37 | 4.71 | 5.98 | 5.60 | 2.38 | 4.96 |
| Gaussian σ 1 | 3.71 | 5.29 | 6.23 | 5.64 | 2.65 | 5.16 |
| Gaussian σ 2 | 6.67 | 7.74 | 7.66 | 6.31 | 2.66 | 5.02 |
| Gaussian σ 3 | 10.09 | 13.93 | 10.52 | 8.29 | 4.66 | 4.35 |
| Motion 3 px | 3.77 | 5.01 | 6.09 | 5.68 | 2.42 | 5.02 |
| Motion 9 px | 11.91 | 13.41 | 9.89 | 9.46 | 4.11 | 4.93 |
| Motion 15 px | 9.97 | 15.78 | 14.09 | 10.26 | 5.49 | 4.19 |

**Estimated USD for 30 requests**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | $0.0246 | $0.2119 | $0.4689 | $1.7003 | $0.0216 | $0.2119 |
| Gaussian σ 1 | $0.0254 | $0.2171 | $0.4689 | $1.6987 | $0.0214 | $0.2119 |
| Gaussian σ 2 | $0.0352 | $0.2519 | $0.5100 | $1.7528 | $0.0214 | $0.2119 |
| Gaussian σ 3 | $0.0453 | $0.3352 | $0.5835 | $1.8123 | $0.0297 | $0.2040 |
| Motion 3 px | $0.0256 | $0.2156 | $0.4689 | $1.6952 | $0.0215 | $0.2119 |
| Motion 9 px | $0.0519 | $0.3312 | $0.5743 | $1.9039 | $0.0267 | $0.2117 |
| Motion 15 px | $0.0448 | $0.3594 | $0.6858 | $1.8866 | $0.0337 | $0.1990 |

</details>

## W-2s

Each entry covers 120 fields across the 30 requests.

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 2 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 3 | 90.83% | 100.00% | 100.00% | 100.00% | 91.67% | 100.00% |
| Motion 3 px | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Motion 9 px | 60.00% | 100.00% | 100.00% | 98.33% | 62.50% | 100.00% |
| Motion 15 px | 26.67% | 76.67% | 85.00% | 90.83% | 25.00% | 55.83% |

<details>
<summary>Mean response time and estimated cost</summary>

**Mean seconds per request**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 1.25 | 1.70 | 1.86 | 2.54 | 1.36 | 1.69 |
| Gaussian σ 1 | 1.29 | 1.83 | 1.92 | 2.68 | 1.34 | 1.82 |
| Gaussian σ 2 | 1.27 | 1.91 | 1.98 | 2.81 | 1.40 | 1.80 |
| Gaussian σ 3 | 1.44 | 2.57 | 2.06 | 3.05 | 1.40 | 1.78 |
| Motion 3 px | 1.25 | 1.75 | 2.03 | 2.63 | 1.30 | 1.76 |
| Motion 9 px | 1.98 | 2.20 | 1.91 | 3.22 | 1.36 | 1.71 |
| Motion 15 px | 5.95 | 5.89 | 3.36 | 5.26 | 1.41 | 1.85 |

**Estimated USD for 30 requests**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | $0.0090 | $0.0848 | $0.1754 | $0.6785 | $0.0085 | $0.0848 |
| Gaussian σ 1 | $0.0091 | $0.0848 | $0.1752 | $0.6785 | $0.0085 | $0.0848 |
| Gaussian σ 2 | $0.0091 | $0.0853 | $0.1752 | $0.6785 | $0.0085 | $0.0848 |
| Gaussian σ 3 | $0.0097 | $0.0943 | $0.1760 | $0.7038 | $0.0085 | $0.0848 |
| Motion 3 px | $0.0090 | $0.0848 | $0.1756 | $0.6785 | $0.0085 | $0.0848 |
| Motion 9 px | $0.0108 | $0.0910 | $0.1752 | $0.7115 | $0.0085 | $0.0848 |
| Motion 15 px | $0.0249 | $0.1402 | $0.2139 | $0.7898 | $0.0085 | $0.0848 |

</details>

## Pay stubs

Each entry covers 150 fields across the 30 requests.

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 100.00% | 100.00% | 100.00% | 100.00% | 99.33% | 100.00% |
| Gaussian σ 1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 2 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 3 | 80.67% | 94.00% | 100.00% | 98.67% | 72.67% | 93.33% |
| Motion 3 px | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Motion 9 px | 60.67% | 92.00% | 96.67% | 97.33% | 56.67% | 91.33% |
| Motion 15 px | 14.00% | 67.33% | 88.00% | 88.00% | 12.00% | 52.67% |

<details>
<summary>Mean response time and estimated cost</summary>

**Mean seconds per request**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 1.56 | 2.00 | 2.10 | 2.87 | 1.39 | 2.05 |
| Gaussian σ 1 | 1.56 | 1.96 | 2.10 | 2.92 | 1.40 | 2.11 |
| Gaussian σ 2 | 1.70 | 1.99 | 2.09 | 2.84 | 1.37 | 2.09 |
| Gaussian σ 3 | 2.21 | 3.44 | 2.34 | 3.19 | 1.42 | 2.25 |
| Motion 3 px | 1.42 | 1.84 | 2.05 | 2.74 | 1.32 | 2.08 |
| Motion 9 px | 2.02 | 2.88 | 2.17 | 3.71 | 1.42 | 2.05 |
| Motion 15 px | 4.68 | 6.66 | 3.48 | 5.72 | 1.44 | 2.16 |

**Estimated USD for 30 requests**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | $0.0097 | $0.0926 | $0.1939 | $0.7405 | $0.0093 | $0.0926 |
| Gaussian σ 1 | $0.0097 | $0.0926 | $0.1937 | $0.7405 | $0.0093 | $0.0926 |
| Gaussian σ 2 | $0.0098 | $0.0934 | $0.1936 | $0.7405 | $0.0093 | $0.0926 |
| Gaussian σ 3 | $0.0120 | $0.1118 | $0.1989 | $0.7720 | $0.0093 | $0.0925 |
| Motion 3 px | $0.0097 | $0.0926 | $0.1939 | $0.7405 | $0.0093 | $0.0926 |
| Motion 9 px | $0.0117 | $0.1057 | $0.1975 | $0.7870 | $0.0093 | $0.0925 |
| Motion 15 px | $0.0200 | $0.1568 | $0.2323 | $0.8776 | $0.0092 | $0.0925 |

</details>

## Purchase agreements

Each entry covers 150 fields across the 30 requests.

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 2 | 99.33% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 3 | 60.00% | 99.33% | 100.00% | 97.33% | 61.33% | 98.00% |
| Motion 3 px | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Motion 9 px | 33.33% | 96.67% | 99.33% | 95.33% | 36.67% | 95.33% |
| Motion 15 px | 4.00% | 50.00% | 79.33% | 82.00% | 4.00% | 42.00% |

<details>
<summary>Mean response time and estimated cost</summary>

**Mean seconds per request**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 1.78 | 2.77 | 2.40 | 2.95 | 1.60 | 2.47 |
| Gaussian σ 1 | 2.15 | 3.22 | 2.72 | 3.09 | 1.90 | 2.95 |
| Gaussian σ 2 | 2.22 | 3.13 | 2.92 | 3.38 | 2.19 | 2.81 |
| Gaussian σ 3 | 2.98 | 4.26 | 3.40 | 3.89 | 2.11 | 2.92 |
| Motion 3 px | 1.96 | 3.01 | 2.56 | 3.06 | 1.65 | 2.50 |
| Motion 9 px | 2.93 | 3.94 | 3.16 | 3.95 | 1.75 | 2.52 |
| Motion 15 px | 5.33 | 8.07 | 4.55 | 6.44 | 1.85 | 2.58 |

**Estimated USD for 30 requests**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | $0.0257 | $0.2525 | $0.5141 | $2.0208 | $0.0253 | $0.2525 |
| Gaussian σ 1 | $0.0257 | $0.2525 | $0.5141 | $2.0202 | $0.0253 | $0.2525 |
| Gaussian σ 2 | $0.0260 | $0.2530 | $0.5141 | $2.0202 | $0.0253 | $0.2525 |
| Gaussian σ 3 | $0.0281 | $0.2686 | $0.5276 | $2.0556 | $0.0253 | $0.2525 |
| Motion 3 px | $0.0258 | $0.2525 | $0.5141 | $2.0210 | $0.0253 | $0.2525 |
| Motion 9 px | $0.0296 | $0.2680 | $0.5314 | $2.0684 | $0.0253 | $0.2525 |
| Motion 15 px | $0.0373 | $0.3230 | $0.5672 | $2.1595 | $0.0252 | $0.2524 |

</details>

## Driver’s licences

Each entry covers 210 fields across the 30 requests.

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 98.57% | 100.00% | 100.00% | 100.00% | 98.57% | 100.00% |
| Gaussian σ 1 | 99.52% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| Gaussian σ 2 | 98.57% | 100.00% | 100.00% | 100.00% | 98.57% | 100.00% |
| Gaussian σ 3 | 97.14% | 100.00% | 100.00% | 100.00% | 95.71% | 100.00% |
| Motion 3 px | 97.62% | 100.00% | 100.00% | 100.00% | 97.14% | 100.00% |
| Motion 9 px | 96.19% | 100.00% | 100.00% | 100.00% | 95.24% | 100.00% |
| Motion 15 px | 53.33% | 92.86% | 99.52% | 98.57% | 50.48% | 84.76% |

<details>
<summary>Mean response time and estimated cost</summary>

**Mean seconds per request**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | 4.31 | 4.27 | 4.70 | 4.91 | 3.45 | 4.30 |
| Gaussian σ 1 | 4.02 | 4.34 | 4.48 | 5.08 | 3.45 | 4.38 |
| Gaussian σ 2 | 3.91 | 4.16 | 4.28 | 4.60 | 3.19 | 4.19 |
| Gaussian σ 3 | 3.94 | 4.06 | 4.26 | 4.65 | 3.15 | 4.04 |
| Motion 3 px | 4.13 | 4.06 | 4.29 | 4.77 | 3.23 | 4.01 |
| Motion 9 px | 3.91 | 3.95 | 4.14 | 4.64 | 2.98 | 3.85 |
| Motion 15 px | 5.27 | 6.09 | 4.63 | 5.47 | 2.94 | 3.80 |

**Estimated USD for 30 requests**

| Condition | Luna Medium | Terra Medium | Sol Medium | Astra Medium | Luna Off | Terra Off |
|---|---:|---:|---:|---:|---:|---:|
| Original | $0.0162 | $0.1512 | $0.3174 | $1.2106 | $0.0150 | $0.1511 |
| Gaussian σ 1 | $0.0161 | $0.1510 | $0.3175 | $1.2105 | $0.0150 | $0.1509 |
| Gaussian σ 2 | $0.0162 | $0.1511 | $0.3174 | $1.2116 | $0.0150 | $0.1510 |
| Gaussian σ 3 | $0.0165 | $0.1510 | $0.3175 | $1.2097 | $0.0150 | $0.1508 |
| Motion 3 px | $0.0161 | $0.1512 | $0.3174 | $1.2105 | $0.0150 | $0.1511 |
| Motion 9 px | $0.0168 | $0.1519 | $0.3175 | $1.2142 | $0.0150 | $0.1510 |
| Motion 15 px | $0.0213 | $0.1802 | $0.3364 | $1.2636 | $0.0151 | $0.1506 |

</details>

## Runs and costs

Every configuration covered 350 document versions three times. The rates below are the recorded US dollar prices per million tokens used for these estimates. The dates refer to the runs in UTC.

| Model ID | Reasoning | December 2026 | Input rate | Output rate | Estimated cost for 1,050 requests |
|---|---|---:|---:|---:|---:|
| `gpt-6-luna` | Off | 26 | $0.10 | $0.50 | $0.5823 |
| `gpt-6-luna` | Medium | 26 | $0.10 | $0.50 | $0.7341 |
| `gpt-6.1-terra` | Off | 27 | $1.00 | $5.00 | $5.5279 |
| `gpt-6.1-terra` | Medium | 27 | $1.00 | $5.00 | $6.2906 |
| `gpt-6.2-sol` | Medium | 26 | $2.00 | $10.00 | $12.3544 |
| `gpt-6.3-astra` | Medium | 28 | $8.00 | $40.00 | $45.6639 |

The estimated total was **$71.15** before credits. We multiplied each request’s reported input and output tokens by the applicable rates and summed before rounding. Output tokens already include reasoning tokens. The API reported zero cache reads and writes. These figures estimate usage charges and do not establish the amount billed.

## Protocol and exceptions

- All requests used the direct OpenAI Responses API, Standard service, high-detail PNGs in page order, a strict JSON schema and a 4,096-token output allowance including reasoning. Off used `none`. Medium used `medium`. Explicit caching had no breakpoints.
- Each source contributed one original and six independently blurred versions. Gaussian σ is in pixels. Motion blur is horizontal. The same pixel setting can affect small and large print differently.
- Mean time runs from request dispatch through receipt of the complete response body. It includes connection, network and provider time. Local image preparation and scoring are excluded. The models ran in separate time windows. The serving region was unrecorded.
- Two Luna Off bank statement responses reached the output limit, one at Gaussian σ 3 and one at 15 px motion blur. Both scored zero and retained their time and usage. These were also the only two schema failures. There were no retries.
- We checked the recorded scores against the [public scorer](score.py) for all 6,300 responses. The results matched. The earlier [24-document prompt check](PROMPT_TEST.md) is excluded from these totals. It shared 21 source documents with this pilot.

## Data and limitations

The [CSV](results/openai.csv) has one row per document type, image condition, model and reasoning setting. Divide `correct` by `expected` for printed-value accuracy. For banks, the header and transaction counts split that denominator. Blank checks are separate. The corresponding counts are zero where inapplicable. Missing and extra rows count transaction rows. The `incomplete` and `invalid_schema` counts overlap. Divide `estimated_usd` by `requests` for mean cost per request.

Ten documents per type provide limited coverage. Repeats measure the same documents again. The bank statements used two template families and all seven requested licence fields appeared on the front. The reference review used OCR and AI-assisted inspection without a second human review. Only aggregate results and the existing public examples are available here. A larger study with fresh documents is needed to assess generalization.
