# Nine-model pilot · v0.4

[Methods](METHODOLOGY.md) · [Primary CSV](results/medium.csv) · [Vertex AI supplement](results/vertex-ai/) · [Earlier OpenAI report](OPENAI.md)

Four OpenAI and five Gemini models each received 1,050 requests at Medium reasoning. The 9,450 attempts cover 50 distinct synthetic documents. We used the Gemini Developer API for all five Google models in these tables.

[Overall accuracy for all nine models](README.md#overall-field-accuracy) · [How the two averages differ](METHODOLOGY.md#overall-field-accuracy)

## What changed with blur?

- On original bank statements, five models read all 636 printed values. Under 9 px motion blur, Gemini 3.8 Flash read 514 of 636 (80.82%), the highest score in that condition.
- At 15 px motion blur, Neon scored zero on statements because all 30 responses hit the output limit. This result alone cannot tell us how much text Neon could read.
- At 9 px motion blur, eight models read every requested licence field. Only Luna scored below 100%. Document types have different fields, text sizes and layouts, so the scores cannot explain which factor caused the difference.

Each cell covers 10 documents × 3 repetitions. The first column of scores uses the original images. The next three use Gaussian blur (σ in pixels). The last three use horizontal motion blur (length in pixels).

Field accuracy includes failed attempts, which score zero. Expand any table for mean time per attempt, cost for all 30 attempts and unfinished counts. A dagger (†) marks cost totals missing usage for one or more attempts. Estimates include the Flash 3.8 promotion and exclude account credits.

[Bank statements](#bank-statements) · [W-2s](#w-2s) · [Pay stubs](#pay-stubs) · [Purchase agreements](#purchase-agreements) · [Driver’s licences](#drivers-licences)

## Bank statements

636 printed values per model and condition include 180 header fields and 456 transaction cells. The CSV tracks 228 blank checks separately.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 98.90% | 99.69% | 75.31% | 11.95% | 98.74% | 21.86% | 9.43% |
| Terra 6.1 | 99.84% | 100.00% | 97.01% | 23.74% | 100.00% | 41.67% | 17.61% |
| Sol 6.2 | 100.00% | 100.00% | 99.37% | 78.93% | 100.00% | 69.18% | 41.67% |
| Astra 6.3 | 100.00% | 100.00% | 94.97% | 58.81% | 100.00% | 71.07% | 35.85% |
| 3.5 Flash-Lite | 99.53% | 98.43% | 97.17% | 50.94% | 99.69% | 47.96% | 32.55% |
| 3.8 Flash | 100.00% | 100.00% | 100.00% | 82.86% | 100.00% | 80.82% | 33.02% |
| Helium | 100.00% | 100.00% | 100.00% | 89.31% | 100.00% | 67.77% | 26.26% |
| 4 Neon | 100.00% | 100.00% | 100.00% | 85.06% | 100.00% | 58.02% | 0.00% |
| 4 Carbon | 99.06% | 99.06% | 96.70% | 90.72% | 96.54% | 69.65% | 11.01% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 3.37 | 3.71 | 6.67 | 10.09 | 3.77 | 11.91 | 9.97 |
| Terra 6.1 | 4.71 | 5.29 | 7.74 | 13.93 | 5.01 | 13.41 | 15.78 |
| Sol 6.2 | 5.98 | 6.23 | 7.66 | 10.52 | 6.09 | 9.89 | 14.09 |
| Astra 6.3 | 5.60 | 5.64 | 6.31 | 8.29 | 5.68 | 9.46 | 10.26 |
| 3.5 Flash-Lite | 4.39 | 4.67 | 4.67 | 4.99 | 4.11 | 4.22 | 4.77 |
| 3.8 Flash | 11.11 | 11.21 | 13.21 | 12.75 | 11.71 | 15.28 | 22.26 |
| Helium | 6.38 | 7.27 | 9.51 | 9.97 | 7.23 | 12.60 | 16.75 |
| 4 Neon | 11.84 | 12.92 | 13.19 | 19.02 | 12.26 | 21.97 | 28.36 |
| 4 Carbon | 14.04 | 15.72 | 18.03 | 20.52 | 15.12 | 26.23 | 51.22 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | $0.0246 | $0.0254 | $0.0352 | $0.0453 | $0.0256 | $0.0519 | $0.0448 |
| Terra 6.1 | $0.2119 | $0.2171 | $0.2519 | $0.3352 | $0.2156 | $0.3312 | $0.3594 |
| Sol 6.2 | $0.4689 | $0.4689 | $0.5100 | $0.5835 | $0.4689 | $0.5743 | $0.6858 |
| Astra 6.3 | $1.7003 | $1.6987 | $1.7528 | $1.8123 | $1.6952 | $1.9039 | $1.8866 |
| 3.5 Flash-Lite | $0.1334 | $0.1450 | $0.1414 | $0.1497 | $0.1231 | $0.1196 | $0.1343 |
| 3.8 Flash | $0.2024 | $0.2036 | $0.2138 | $0.2188 | $0.1995 | $0.2608 | $0.3658 |
| Helium | $0.4803 | $0.4910 | $0.5183 | $0.6247 | $0.4906 | $0.7830 | $0.9743 |
| 4 Neon | $1.0433 | $1.0457 | $1.1084 | $1.5773 | $1.0775 | $1.8006 | $2.1336 |
| 4 Carbon | $0.8570 | $0.8732 | $1.0871 | $1.3908 | $0.8838 | $1.7167 | $2.7242 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Terra 6.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sol 6.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Astra 6.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| Helium | 0 | 0 | 0 | 0 | 0 | 1 | 12 |
| 4 Neon | 0 | 0 | 0 | 1 | 0 | 7 | 30 |
| 4 Carbon | 0 | 0 | 0 | 0 | 0 | 2 | 25 |

</details>

## W-2s

120 fields per model and condition.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 100.00% | 100.00% | 100.00% | 90.83% | 100.00% | 60.00% | 26.67% |
| Terra 6.1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 76.67% |
| Sol 6.2 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 85.00% |
| Astra 6.3 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.33% | 90.83% |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 99.17% | 59.17% |
| 3.8 Flash | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 74.17% |
| Helium | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 97.50% | 79.17% |
| 4 Neon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.33% | 66.67% |
| 4 Carbon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 82.50% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 1.25 | 1.29 | 1.27 | 1.44 | 1.25 | 1.98 | 5.95 |
| Terra 6.1 | 1.70 | 1.83 | 1.91 | 2.57 | 1.75 | 2.20 | 5.89 |
| Sol 6.2 | 1.86 | 1.92 | 1.98 | 2.06 | 2.03 | 1.91 | 3.36 |
| Astra 6.3 | 2.54 | 2.68 | 2.81 | 3.05 | 2.63 | 3.22 | 5.26 |
| 3.5 Flash-Lite | 1.99 | 2.18 | 2.26 | 2.35 | 2.11 | 2.05 | 2.12 |
| 3.8 Flash | 5.29 | 6.24 | 6.21 | 6.25 | 5.69 | 6.85 | 13.58 |
| Helium | 3.39 | 3.45 | 3.49 | 3.89 | 3.44 | 3.96 | 7.08 |
| 4 Neon | 6.69 | 6.60 | 6.64 | 7.61 | 6.53 | 7.63 | 17.26 |
| 4 Carbon | 7.14 | 6.58 | 6.12 | 7.60 | 6.67 | 6.77 | 14.50 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | $0.0090 | $0.0091 | $0.0091 | $0.0097 | $0.0090 | $0.0108 | $0.0249 |
| Terra 6.1 | $0.0848 | $0.0848 | $0.0853 | $0.0943 | $0.0848 | $0.0910 | $0.1402 |
| Sol 6.2 | $0.1754 | $0.1752 | $0.1752 | $0.1760 | $0.1756 | $0.1752 | $0.2139 |
| Astra 6.3 | $0.6785 | $0.6785 | $0.6785 | $0.7038 | $0.6785 | $0.7115 | $0.7898 |
| 3.5 Flash-Lite | $0.0234 | $0.0325 | $0.0298 | $0.0320 | $0.0289 | $0.0295 | $0.0303 |
| 3.8 Flash | $0.0591 | $0.0621 | $0.0583 | $0.0573 | $0.0587 | $0.0717 | $0.1732 |
| Helium | $0.1485 | $0.1542 | $0.1543 | $0.1768 | $0.1551 | $0.1937 | $0.3609 |
| 4 Neon | $0.3095 | $0.3069 | $0.3251 | $0.3601 | $0.3240 | $0.4281 | $1.1193 |
| 4 Carbon | $0.2549 | $0.2603 | $0.2582 | $0.2681 | $0.2554 | $0.2951 | $0.6877 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Terra 6.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sol 6.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Astra 6.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Helium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 Neon | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| 4 Carbon | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

</details>

## Pay stubs

150 fields per model and condition.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 100.00% | 100.00% | 100.00% | 80.67% | 100.00% | 60.67% | 14.00% |
| Terra 6.1 | 100.00% | 100.00% | 100.00% | 94.00% | 100.00% | 92.00% | 67.33% |
| Sol 6.2 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 96.67% | 88.00% |
| Astra 6.3 | 100.00% | 100.00% | 100.00% | 98.67% | 100.00% | 97.33% | 88.00% |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 93.33% | 62.67% |
| 3.8 Flash | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 94.67% | 71.33% |
| Helium | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 96.00% | 84.00% |
| 4 Neon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.67% | 80.00% |
| 4 Carbon | 100.00% | 96.67% | 100.00% | 100.00% | 100.00% | 91.33% | 81.33% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 1.56 | 1.56 | 1.70 | 2.21 | 1.42 | 2.02 | 4.68 |
| Terra 6.1 | 2.00 | 1.96 | 1.99 | 3.44 | 1.84 | 2.88 | 6.66 |
| Sol 6.2 | 2.10 | 2.10 | 2.09 | 2.34 | 2.05 | 2.17 | 3.48 |
| Astra 6.3 | 2.87 | 2.92 | 2.84 | 3.19 | 2.74 | 3.71 | 5.72 |
| 3.5 Flash-Lite | 1.86 | 2.17 | 2.13 | 2.13 | 1.81 | 1.89 | 2.14 |
| 3.8 Flash | 4.92 | 5.99 | 5.46 | 6.08 | 5.04 | 8.15 | 13.47 |
| Helium | 3.37 | 3.42 | 3.87 | 4.20 | 3.47 | 5.31 | 6.77 |
| 4 Neon | 6.14 | 6.65 | 6.85 | 6.90 | 7.26 | 8.57 | 15.54 |
| 4 Carbon | 8.93 | 7.13 | 5.79 | 10.78 | 7.40 | 8.99 | 10.34 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | $0.0097 | $0.0097 | $0.0098 | $0.0120 | $0.0097 | $0.0117 | $0.0200 |
| Terra 6.1 | $0.0926 | $0.0926 | $0.0934 | $0.1118 | $0.0926 | $0.1057 | $0.1568 |
| Sol 6.2 | $0.1939 | $0.1937 | $0.1936 | $0.1989 | $0.1939 | $0.1975 | $0.2323 |
| Astra 6.3 | $0.7405 | $0.7405 | $0.7405 | $0.7720 | $0.7405 | $0.7870 | $0.8776 |
| 3.5 Flash-Lite | $0.0231 | $0.0245 | $0.0257 | $0.0282 | $0.0242 | $0.0239 | $0.0318 |
| 3.8 Flash | $0.0605 | $0.0605 | $0.0644 | $0.0724 | $0.0589 | $0.1137 | $0.1666 |
| Helium | $0.1694 | $0.1726 | $0.1866 | $0.2149 | $0.1670 | $0.2814 | $0.3593 |
| 4 Neon | $0.3176 | $0.3257 | $0.3535 | $0.4113 | $0.3245 | $0.5094 | $1.0217 |
| 4 Carbon | $0.2494 | $0.2409† | $0.2655 | $0.3001 | $0.2754 | $0.3691† | $0.5104† |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Terra 6.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sol 6.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Astra 6.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Helium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 Neon | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 4 Carbon | 0 | 1 | 0 | 0 | 0 | 1 | 1 |

</details>

## Purchase agreements

150 fields per model and condition.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 100.00% | 100.00% | 99.33% | 60.00% | 100.00% | 33.33% | 4.00% |
| Terra 6.1 | 100.00% | 100.00% | 100.00% | 99.33% | 100.00% | 96.67% | 50.00% |
| Sol 6.2 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 99.33% | 79.33% |
| Astra 6.3 | 100.00% | 100.00% | 100.00% | 97.33% | 100.00% | 95.33% | 82.00% |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 96.67% | 39.33% |
| 3.8 Flash | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 96.67% | 55.33% |
| Helium | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.67% | 68.67% |
| 4 Neon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 44.67% |
| 4 Carbon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 62.00% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 1.78 | 2.15 | 2.22 | 2.98 | 1.96 | 2.93 | 5.33 |
| Terra 6.1 | 2.77 | 3.22 | 3.13 | 4.26 | 3.01 | 3.94 | 8.07 |
| Sol 6.2 | 2.40 | 2.72 | 2.92 | 3.40 | 2.56 | 3.16 | 4.55 |
| Astra 6.3 | 2.95 | 3.09 | 3.38 | 3.89 | 3.06 | 3.95 | 6.44 |
| 3.5 Flash-Lite | 3.09 | 3.23 | 3.37 | 3.55 | 2.88 | 3.28 | 3.59 |
| 3.8 Flash | 8.26 | 7.75 | 7.57 | 7.82 | 7.98 | 7.84 | 11.25 |
| Helium | 4.29 | 5.08 | 5.69 | 5.65 | 4.57 | 5.37 | 11.45 |
| 4 Neon | 7.47 | 7.10 | 7.65 | 8.52 | 7.80 | 8.19 | 24.02 |
| 4 Carbon | 7.36 | 7.24 | 8.56 | 10.77 | 7.42 | 8.36 | 29.62 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | $0.0257 | $0.0257 | $0.0260 | $0.0281 | $0.0258 | $0.0296 | $0.0373 |
| Terra 6.1 | $0.2525 | $0.2525 | $0.2530 | $0.2686 | $0.2525 | $0.2680 | $0.3230 |
| Sol 6.2 | $0.5141 | $0.5141 | $0.5141 | $0.5276 | $0.5141 | $0.5314 | $0.5672 |
| Astra 6.3 | $2.0208 | $2.0202 | $2.0202 | $2.0556 | $2.0210 | $2.0684 | $2.1595 |
| 3.5 Flash-Lite | $0.0684 | $0.0755 | $0.0763 | $0.0782 | $0.0634 | $0.0696 | $0.0804 |
| 3.8 Flash | $0.1359 | $0.1345 | $0.1354 | $0.1374 | $0.1367 | $0.1408 | $0.2043 |
| Helium | $0.2933 | $0.2951 | $0.3094 | $0.3208 | $0.2927 | $0.3539 | $0.6124 |
| 4 Neon | $0.5788 | $0.5872 | $0.6144 | $0.6733 | $0.5911 | $0.6903 | $1.7250 |
| 4 Carbon | $0.6191 | $0.6050 | $0.6123 | $0.6147 | $0.5721 | $0.6620 | $1.7190 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Terra 6.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sol 6.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Astra 6.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Helium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 Neon | 0 | 0 | 0 | 0 | 0 | 0 | 13 |
| 4 Carbon | 0 | 0 | 0 | 0 | 0 | 0 | 7 |

</details>

## Driver’s licences

210 fields per model and condition. The seven requested fields appear on the front of every licence.

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 98.57% | 99.52% | 98.57% | 97.14% | 97.62% | 96.19% | 53.33% |
| Terra 6.1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 92.86% |
| Sol 6.2 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 99.52% |
| Astra 6.3 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.57% |
| 3.5 Flash-Lite | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 89.05% |
| 3.8 Flash | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 97.62% |
| Helium | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.10% |
| 4 Neon | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 98.57% |
| 4 Carbon | 100.00% | 96.67% | 100.00% | 100.00% | 100.00% | 100.00% | 99.52% |

<details>
<summary>Mean seconds, estimated cost and unfinished requests</summary>


**Mean seconds per attempt**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 4.31 | 4.02 | 3.91 | 3.94 | 4.13 | 3.91 | 5.27 |
| Terra 6.1 | 4.27 | 4.34 | 4.16 | 4.06 | 4.06 | 3.95 | 6.09 |
| Sol 6.2 | 4.70 | 4.48 | 4.28 | 4.26 | 4.29 | 4.14 | 4.63 |
| Astra 6.3 | 4.91 | 5.08 | 4.60 | 4.65 | 4.77 | 4.64 | 5.47 |
| 3.5 Flash-Lite | 4.25 | 4.45 | 4.20 | 4.41 | 4.22 | 4.14 | 4.21 |
| 3.8 Flash | 7.48 | 8.68 | 8.10 | 7.93 | 8.34 | 7.83 | 10.26 |
| Helium | 6.13 | 6.72 | 6.47 | 6.42 | 5.84 | 5.89 | 7.81 |
| 4 Neon | 9.43 | 9.32 | 9.46 | 9.55 | 9.40 | 9.00 | 12.38 |
| 4 Carbon | 10.32 | 9.84 | 9.64 | 10.08 | 11.41 | 11.28 | 13.05 |

**Estimated USD per 30 attempts**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | $0.0162 | $0.0161 | $0.0162 | $0.0165 | $0.0161 | $0.0168 | $0.0213 |
| Terra 6.1 | $0.1512 | $0.1510 | $0.1511 | $0.1510 | $0.1512 | $0.1519 | $0.1802 |
| Sol 6.2 | $0.3174 | $0.3175 | $0.3174 | $0.3175 | $0.3174 | $0.3175 | $0.3364 |
| Astra 6.3 | $1.2106 | $1.2105 | $1.2116 | $1.2097 | $1.2105 | $1.2142 | $1.2636 |
| 3.5 Flash-Lite | $0.0757 | $0.0767 | $0.0757 | $0.0776 | $0.0733 | $0.0790 | $0.0793 |
| 3.8 Flash | $0.1065 | $0.1121 | $0.1140 | $0.1114 | $0.1133 | $0.1115 | $0.1437 |
| Helium | $0.2793 | $0.2918 | $0.2835 | $0.2774 | $0.2776 | $0.2869 | $0.3899 |
| 4 Neon | $0.6513 | $0.6153 | $0.6277 | $0.6239 | $0.6283 | $0.6226 | $0.8059 |
| 4 Carbon | $0.5225 | $0.4997† | $0.5001 | $0.4822 | $0.5421 | $0.5424 | $0.5319 |

**Unfinished requests out of 30**

| Model | Original | σ 1 | σ 2 | σ 3 | 3 px | 9 px | 15 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Luna 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Terra 6.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sol 6.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Astra 6.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.5 Flash-Lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 Flash | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Helium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 Neon | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 Carbon | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

</details>

## Reliability

Of 9,450 attempts, 116 hit the output limit and four had delivery failures. The four delivery failures were three HTTP 429 responses and one broken connection on Carbon. After a pause the runner sent the remaining seven scheduled requests. It did not retry failed cases.

| Model | Token limit | Other failures | Reported cache reads (requests) | Missing costs |
| --- | ---: | ---: | ---: | ---: |
| Luna 6 | 0 | 0 | 0 | 0 |
| Terra 6.1 | 0 | 0 | 0 | 0 |
| Sol 6.2 | 0 | 0 | 0 | 0 |
| Astra 6.3 | 0 | 0 | 0 | 0 |
| 3.5 Flash-Lite | 0 | 0 | 1 | 0 |
| 3.8 Flash | 8 | 0 | 2 | 0 |
| Helium | 13 | 0 | 0 | 0 |
| 4 Neon | 59 | 0 | 0 | 0 |
| 4 Carbon | 36 | 4 | 0 | 4 |

The 4,200 OpenAI Medium attempts are reused from v0.3. The two Luna Off cutoffs belong only to the [earlier comparison](OPENAI.md). Timing includes network delays, and runs occurred at different times. These are descriptive pilot results.
