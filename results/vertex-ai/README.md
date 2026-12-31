# Vertex AI supplement · v0.4

[Vertex AI CSV](medium.csv) · [Methodology](../../METHODOLOGY.md) · [Primary comparison](../../RESULTS.md)

These 3,150 attempts ran on 29 December 2026 UTC through the Vertex AI global endpoint. They are excluded from the primary comparison. Each returned model version matched its requested ID. This supplement keeps the original Flash runs and the Vertex Argon run. Google [redirects eligible Argon requests to Carbon on the Gemini Developer API](https://aistudio.google.com/docs/deprecations).

The Flash models later ran through the Gemini Developer API with the same request bodies. The runs occurred at different times. Differences in speed or accuracy cannot be attributed to the API alone.

## Overall field accuracy

| Model | Equal weight per document type | All fields pooled | Correct fields out of 8,862 |
|---|---:|---:|---:|
| Gemini 4 Argon | 96.05% | 93.60% | 8,295 |
| Gemini 3.8 Flash | 93.14% | 89.81% | 7,959 |
| Gemini 3.5 Flash-Lite | 90.12% | 84.79% | 7,514 |

The first percentage averages the 35 document-type and image-condition scores. The second divides all correct fields by all expected fields. Both include failures. [Calculation details](../../METHODOLOGY.md#overall-field-accuracy)

**Where did Argon stand out?** Its score exceeded the highest of the [nine primary scores](../../RESULTS.md) in four of 35 comparisons. Three were bank statements (Gaussian σ 3, motion 9 px and motion 15 px). The fourth was driver’s licences at 15 px motion blur. Argon tied the highest score in 26 comparisons and scored lower in five. These counts use unrounded field ratios. The runs differ in model, API and timing, so the results do not isolate a platform effect.

## Results by document type

Each cell covers 10 documents × 3 repetitions. The first column of scores uses the original images. The next three use Gaussian blur (σ in pixels). The last three use horizontal motion blur (length in pixels).

Field accuracy includes failed attempts, which score zero. Expand any table for mean time per attempt, cost for all 30 attempts and unfinished counts. A dagger (†) marks cost totals missing usage for one or more attempts. Estimates include the Flash 3.8 promotion and exclude account credits.

[Bank statements](#bank-statements) · [W-2s](#w-2s) · [Pay stubs](#pay-stubs) · [Purchase agreements](#purchase-agreements) · [Driver’s licences](#drivers-licences)

## Bank statements

636 printed values per model and condition include 180 header fields and 456 transaction cells. The CSV tracks 228 blank checks separately.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 98.90% | 98.11% | 98.27% | 57.70% | 98.90% | 44.03% | 32.08% |
| 3.8 Flash | 100.00% | 100.00% | 99.84% | 84.12% | 100.00% | 73.27% | 30.19% |
| 4 Argon | 100.00% | 100.00% | 100.00% | 93.87% | 100.00% | 84.43% | 46.86% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 4.56 | 5.02 | 6.50 | 5.62 | 4.80 | 5.67 | 5.68 |
| 3.8 Flash | 10.83 | 11.39 | 12.43 | 12.63 | 12.53 | 14.89 | 22.79 |
| 4 Argon | 9.82 | 11.64 | 11.57 | 11.74 | 11.05 | 12.12 | 12.68 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | $0.1240 | $0.1341 | $0.1405 | $0.1369 | $0.1272 | $0.1453 | $0.1503 |
| 3.8 Flash | $0.2137 | $0.2122 | $0.2217 | $0.2340 | $0.2066 | $0.2571 | $0.3924 |
| 4 Argon | $0.6507 | $0.6440 | $0.6641 | $0.7423 | $0.6515 | $0.6899 | $0.7441 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 0 | 1 | 8 |
| 4 Argon | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

## W-2s

120 fields per model and condition.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 99.17% | 56.67% |
| 3.8 Flash | 100.00% | 100.00% | 100.00% | 100.00% | 96.67% | 100.00% | 74.17% |
| 4 Argon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.33% | 88.33% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 2.04 | 2.74 | 2.48 | 4.28 | 2.12 | 2.22 | 2.35 |
| 3.8 Flash | 6.98 | 8.09 | 6.36 | 6.39 | 10.84 | 8.18 | 10.72 |
| 4 Argon | 5.06 | 5.89 | 6.37 | 4.72 | 9.67 | 4.84 | 6.04 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | $0.0238 | $0.0269 | $0.0257 | $0.0252 | $0.0240 | $0.0285 | $0.0289 |
| 3.8 Flash | $0.0651 | $0.0670 | $0.0638 | $0.0658 | $0.0605† | $0.0790 | $0.1424 |
| 4 Argon | $0.2286 | $0.2282 | $0.2306 | $0.2265 | $0.2298 | $0.2341 | $0.2512 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 4 Argon | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

## Pay stubs

150 fields per model and condition.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 94.00% | 57.33% |
| 3.8 Flash | 96.67% | 100.00% | 100.00% | 100.00% | 100.00% | 91.33% | 76.00% |
| 4 Argon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 96.00% | 80.00% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 2.02 | 2.20 | 2.92 | 2.27 | 2.45 | 2.12 | 2.53 |
| 3.8 Flash | 7.16 | 6.59 | 6.38 | 7.43 | 5.77 | 11.57 | 12.77 |
| 4 Argon | 5.13 | 5.24 | 5.45 | 5.40 | 5.77 | 7.30 | 11.25 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | $0.0200 | $0.0247 | $0.0248 | $0.0271 | $0.0249 | $0.0254 | $0.0370 |
| 3.8 Flash | $0.0621† | $0.0637 | $0.0697 | $0.0733 | $0.0657 | $0.0738† | $0.1739 |
| 4 Argon | $0.2503 | $0.2478 | $0.2558 | $0.2507 | $0.2457 | $0.2625 | $0.2966† |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 4 Argon | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

</details>

## Purchase agreements

150 fields per model and condition.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 96.00% | 34.00% |
| 3.8 Flash | 100.00% | 96.67% | 96.67% | 100.00% | 96.67% | 97.33% | 57.33% |
| 4 Argon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 74.00% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 3.05 | 3.53 | 3.48 | 3.36 | 3.01 | 3.30 | 3.21 |
| 3.8 Flash | 7.78 | 12.82 | 10.45 | 10.10 | 12.35 | 9.91 | 17.25 |
| 4 Argon | 5.47 | 8.47 | 6.98 | 8.46 | 6.13 | 9.52 | 7.57 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | $0.0666 | $0.0719 | $0.0663 | $0.0654 | $0.0663 | $0.0620 | $0.0712 |
| 3.8 Flash | $0.1392 | $0.1348† | $0.1327† | $0.1405 | $0.1327† | $0.1564 | $0.2362 |
| 4 Argon | $0.5149 | $0.4828 | $0.5015 | $0.4825 | $0.5279 | $0.5097 | $0.5706 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| 4 Argon | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

## Driver’s licences

210 fields per model and condition. The seven requested fields appear on the front of every licence.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 89.05% |
| 3.8 Flash | 100.00% | 96.67% | 100.00% | 100.00% | 100.00% | 100.00% | 96.19% |
| 4 Argon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 4.78 | 5.27 | 4.58 | 4.72 | 5.49 | 4.83 | 4.84 |
| 3.8 Flash | 11.51 | 13.67 | 11.14 | 11.32 | 12.41 | 9.91 | 12.58 |
| 4 Argon | 7.90 | 9.11 | 9.76 | 8.95 | 7.44 | 7.65 | 8.74 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | $0.0740 | $0.0821 | $0.0759 | $0.0806 | $0.0742 | $0.0793 | $0.0779 |
| 3.8 Flash | $0.1233 | $0.1241† | $0.1239 | $0.1233 | $0.1299 | $0.1206 | $0.1604 |
| 4 Argon | $0.4214 | $0.4243 | $0.4213 | $0.4469 | $0.4297 | $0.4118 | $0.4315 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 4 Argon | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

## Reliability

The 3.8 Flash run had nine cutoffs, five disconnected requests and two timeouts. Argon had one timeout. All 17 attempts remain in the denominators. Eight requests lacked usage data.

| Model | Token limit | Other failures | Reported cache reads (requests) | Missing costs |
| --- | ---: | ---: | ---: | ---: |
| 3.5 Flash-Lite | 0 | 0 | 4 | 0 |
| 3.8 Flash | 9 | 7 | 2 | 7 |
| 4 Argon | 0 | 1 | 14 | 1 |
