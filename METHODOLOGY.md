# How we ran the v0.4 pilot

[Results](RESULTS.md) · [Primary CSV](results/medium.csv) · [Scoring rules](SCORING.md) · [Vertex AI supplement](results/vertex-ai/)

We measured how accurately, quickly and cheaply models could extract printed fields as image quality changed. We supplied the document type. The task did not include classification, financial calculations, authenticity checks or lending decisions.

## What counts as one observation?

We used ten complete synthetic US documents of each type. The 50 source documents contain 91 pages. For every document, we kept one clear version and made six blurred versions. Each request included all pages of one version in order. Every model saw the same 350 inputs three times.

| Group | Models | Attempts per model | Total attempts |
|---|---:|---:|---:|
| OpenAI Responses API, Medium runs reused from v0.3 | 4 | 1,050 | 4,200 |
| Gemini Developer API through AI Studio | 5 | 1,050 | 5,250 |
| **Primary comparison** | **9** | | **9,450** |
| Separate Vertex AI supplement | 3 | 1,050 | 3,150 |

Each accuracy cell covers 30 requests on ten source documents. Repeats measure variation on those documents. The seven versions share the same underlying content. The [earlier report](OPENAI.md) also includes 2,100 Off requests for Luna and Terra. We excluded those requests from v0.4.

## Images and prompts

- We used PNG pages with a longest side of 1,684 pixels. The [generator](generate.cjs) starts each transformation from the original, yielding 637 page images. We used Node 25.6.1 and sharp 0.35.6.
- Gaussian blur uses σ of 1, 2 or 3 pixels, approximated with three extended box passes per axis. Horizontal motion blur averages over 3, 9 or 15 pixels. Both replicate edges. The levels have different physical meanings.
- Each document type has a fixed [prompt](prompts/) and [response format](schemas/). No answer sheet, file name or blur label went to the model. The prompt asks for a best reading of difficult visible text. See the [field list](README.md#what-to-extract).
- We used three rounds, each covering every input once. A deterministic shuffle used the seed `pilot-v1` and the round number. Round one began with one clear example per type. The Medium cases followed the same order across models.
- We ran the five Gemini models individually, one request at a time. We excluded exploratory access checks and interrupted parallel runs. The first ten checks within each complete run count once. We verified matching Gemini request bodies for all 1,050 positions across both Google APIs.

## API settings

All runs requested Medium reasoning and allowed 4,096 output tokens, including reasoning. Providers may allocate different amounts of computation to the same setting. Model names below are the requested API IDs. The runs used separate time windows, with no assumption of identical server load or hardware.

| API | Input and output settings |
|---|---|
| OpenAI Responses | Standard service, high-detail images, reasoning effort `medium` and strict structured output. Serving region unrecorded. |
| Gemini Developer API | Standard service at `generativelanguage.googleapis.com`, high media resolution, thinking level `MEDIUM`, JSON output. Serving region unrecorded. |
| Vertex AI supplement | Global endpoint and the same Gemini generation settings as the Developer API. |

The Gemini request builder removed the JSON Schema keywords `$schema` and `pattern` from object definitions for compatibility. We checked completed responses against the original schemas separately. The requested fields and scoring rules stayed the same. Providers could still implement image processing and schema enforcement differently.

We used no explicit caching. Both CSVs report cache reads from returned usage. A missing cache field contributes no reported reads and cannot establish that no internal caching occurred.

## Scoring and failures

For a given document type, model and image condition, divide the number of correct printed values by all expected printed values across 30 attempts. We pool field counts within that group, so statements with more selected transactions contribute more values. The primary results compare models within each document type and image condition.

For bank statements, the first two actual transactions on each page are scored in printed order. A statement period earns one point only if both dates match. Blank cells are checked separately. See [the scorer](score.py) and [field rules](SCORING.md).

Truncation, unparseable output or delivery failure earns zero for the entire response. Missing fields in an otherwise complete object lose their own points. Each attempt stays in the denominator. We rescored all 8,400 Gemini attempts across both APIs against the public scorer and matched the saved counts. The [v0.3 checks](OPENAI.md#protocol-and-exceptions) covered the OpenAI runs.

## Overall field accuracy

The [primary summary](README.md#overall-field-accuracy) and [Vertex AI summary](results/vertex-ai/#overall-field-accuracy) use the same calculations on separate CSVs. Group rows by model within each file. Use the counts before rounding.

- **Equal weight per document type.** Calculate `correct / expected` for each of the 35 rows per model. Average the 35 ratios and multiply by 100. Each document type contributes one fifth and each image condition one seventh.
- **All fields pooled.** Divide the sum of `correct` by the sum of `expected` and multiply by 100. Bank statements supply 4,452 of 8,862 scored values (50.24%) because the task includes transaction cells.

For example, Sol averaged 95.34% with equal weights and read 8,083 of 8,862 fields correctly (91.21%) when pooled. Both summaries include all three repetitions and score incomplete responses as zero. The 8,862 values include repeated observations of the same fields. Small differences between averages do not establish a reliable lead on new documents.

## Timing and cost

Elapsed time starts at request dispatch and ends when the body arrives or the attempt fails. It includes network time. It excludes local preparation, scoring and pauses between requests. Differences between runs cannot isolate model computation time.

The table records rates used in the benchmark in USD per million tokens. All dates are in December 2026 UTC. The four OpenAI runs reported zero cache reads. A dash means we needed no cached rate for that calculation.

| API model ID | Run date | Input | Cached input | Output |
|---|---:|---:|---:|---:|
| `gpt-6-luna` | 26 | 0.10 | — | 0.50 |
| `gpt-6.1-terra` | 27 | 1.00 | — | 5.00 |
| `gpt-6.2-sol` | 26 | 2.00 | — | 10.00 |
| `gpt-6.3-astra` | 28 | 8.00 | — | 40.00 |
| `gemini-3.5-flash-lite` | 31 | 0.30 | 0.03 | 2.50 |
| `gemini-3.8-flash` | 31 | 1.50 | 0.15 | 7.50 |
| `gemini-helium` | 30 | 1.50 | 0.075 | 7.50 |
| `gemini-4-neon` | 30 | 3.00 | 0.15 | 15.00 |
| `gemini-4-carbon` | 31 | 4.00 | 0.20 | 20.00 |

For each request, subtract cached tokens from total input before applying the regular input rate. Add the cached input charge and the output charge. Output includes reasoning tokens once. Sum before rounding. The [Gemini pricing schedule](https://aistudio.google.com/docs/pricing#gemini-3.8-flash) discounted all three Flash 3.8 rates by 50% through December 31. We show the discounted estimates in the tables. Account credits and taxes are excluded.

The [separate Vertex runs](results/vertex-ai/) on December 29 used the same recorded rates for the two Flash models and 4.00, 0.20 and 20.00 for `gemini-4-argon`. Google [redirects eligible Argon requests on the Developer API to Carbon](https://aistudio.google.com/docs/deprecations). We retained Argon only in the Vertex supplement, where successful requests returned the Argon ID.

## Reading the CSV files

Both files contain one row per document type, image condition and model, with the API and reasoning setting recorded explicitly.

- `accuracy_percent` is 100 × `correct` / `expected`. Header and transaction counts split the bank denominator. Blank counts are separate. Zeroes in those columns for other document types mean the split does not apply.
- `incomplete` equals `cutoffs` plus `other_failures`. The `invalid_schema` count overlaps those failures. Do not add it to the total.
- `mean_seconds` includes all 30 attempts. `list_usd` uses undiscounted rates. `estimated_usd` includes the promotion. Both cost columns sum known usage only. A positive `unknown_cost_requests` count means the total is incomplete.
- Token counts cover returned usage. Cached input is part of input, and reasoning is part of output. `cached_requests` counts requests with positive reported cache reads.

## Limits of the pilot

Only ten distinct documents represent each category. The bank statements use two template families. Every requested licence field appears on the front. Fixed pixel blur affects small and large text differently. These comparisons cannot isolate the effects of page count, font size or layout.

The [prompt check](PROMPT_TEST.md) shared 21 source documents with the pilot. Reference answers received OCR and AI-assisted review without a second human review. The public package contains aggregate results and [five examples](samples/). The remaining inputs and raw responses are private, which limits independent replication. Treat these findings as exploratory.
