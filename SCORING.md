# Study 1 — Measurements and scoring

Scoring rules are defined separately below for each document type.

- Compare extracted values with checked answers.
- Give each scored field or transaction cell 1 point if correct, otherwise 0.
- No partial credit within a field.

## Bank statement scoring — six fields
- Text fields: ignore capitalization and repeated/leading/trailing whitespace. Do not silently correct spelling or expand abbreviations.
- Account numbers: exact match, preserving leading zeros and masking.
- Dates: exact match after normalization to YYYY-MM-DD.
- Statement period: start and end must both match to earn one point.
- Absent information or blank cells: null is correct.
- Present information returned incorrectly, omitted or as null: 0 points.
- Failed, truncated or unparseable responses score zero. For complete objects, an omitted key loses its individual point. Track schema violations separately.

## Bank statement scoring — amounts
- Compare the exact monetary value using decimal arithmetic.
- Ignore formatting differences such as currency symbols, thousands separators and trailing decimal zeros: $1,234.50 and 1234.5 match.
- Preserve the sign: -100 and 100 do not match. Accounting parentheses indicate a negative amount where that convention applies.
- Do not convert currencies, round away discrepancies or calculate missing amounts.
- A printed zero is a value; a blank cell is null. They are not interchangeable.

## Bank statement scoring — transaction cells
- Check six keys per row. Use the first two actual transactions per page in printed order across all sections. Skip balance-only rows, headings and totals.
- If a column is labeled Amount, copy its signed string into `amount`. Set `debit` and `credit` to null, even if the section title indicates the direction.
- In separate debit and credit columns, copy the value from its printed column. Set `amount` and any blank cells to null. Include a balance only when printed on that row.
- For example, a printed amount of `-150.00` belongs in `amount`. Returning `150.00` under `debit` misses the amount and incorrectly fills a blank.
- Across headers and transaction cells, use `correct / total` for reference values that are present, and `blank_correct / blank_total` for expected nulls. Only an explicit null passes a blank check. Report a zero denominator as unavailable. The period remains one field.
- The `points` map includes both groups. A document is error-free only if both groups match and there are no missing or extra rows.
- Match rows to the checked answer sheet in page order, then row order. Wrapped description lines belong to the same transaction.
- Use date, text and amount rules above for the corresponding cells.
- A value in the wrong row or column is incorrect, even if it appears elsewhere in the document.
- Missing requested rows: all their expected cells score 0.
- Only actual requested rows count; do not invent a second row where only one exists.
- Record extra/unrequested rows separately; they earn no points.

## ID scoring
- Seven fields; one point each, no partial credit within a field.
- Compare first, middle (if present) and last names in that order. Preserve initials and hyphens. Ignore capitalization and extra spaces.
- Licence number: exact match, including letters, leading zeros and masking.
- Issuing state: accept the equivalent state abbreviation or full name.
- Date of birth, issue date and expiry date: each must match after normalization to YYYY-MM-DD.
- Address: match ignoring capitalization and extra spaces; do not automatically expand abbreviations (ST and STREET are not identical).
- Null is correct only when the field is absent or blank.
- Incorrect or omitted values: zero points.
- Incomplete response: 0/7.
- Score the printed expiry date, not whether the licence is currently valid.

## W-2 scoring
- Four fields; one point each, no partial credit within a field.
- Tax year: exact year.
- Employee name and employer name: each must match ignoring capitalization and extra spaces.
- Wages: exact monetary value; ignore currency symbols, commas and trailing decimal zeros. Preserve the sign.
- Null is correct only if the field is absent or blank; printed zero and blank are different.
- Incorrect or omitted values: zero points.
- Incomplete response: 0/4.

## Purchase agreement scoring
- Five fields; one point each, no partial credit within a field.
- Buyer names: all names must match; ignore capitalization, extra spaces and order. Missing or extra names make this field incorrect.
- Seller names: same rules as buyer names.
- Property address: match ignoring capitalization and extra spaces; keep abbreviations as printed.
- Purchase price: exact monetary value; ignore currency symbols, commas and trailing decimal zeros. Preserve the sign.
- Closing date: correct explicitly printed date, normalized to YYYY-MM-DD. Do not calculate it from relative wording such as 30 days after acceptance.
- Null is correct only for absent or blank information; printed zero and blank are different.
- Incorrect or omitted values: zero points.
- Incomplete response: 0/5.

## Pay stub scoring
- Five fields; one point each, no partial credit within a field.
- Employee name and employer name: each must match ignoring capitalization and extra spaces.
- Pay date: correct payment date, normalized to YYYY-MM-DD.
- Gross pay: exact current-period amount, not year-to-date.
- Net pay: exact current-period amount, not year-to-date.
- Amounts: ignore currency symbols, commas and trailing decimal zeros; preserve the sign. Printed zero and blank are different.
- Null is correct only for absent or blank information.
- Incorrect or omitted values: zero points.
- Incomplete response: 0/5.

## Reporting
- Divide correct items by expected items. For banks, report printed and blank scores separately as specified above.
- Keep each document type separate: its own scoring rules and accuracy, speed and cost results. Do not calculate a combined score across types.
- Scoring rules for all five document types are defined separately above. Preserve per-document scores.
- Speed: time to receive the complete answer.
- Cost: usage-based cost per document and experiment.
- Record preprocessing time separately.
- Record errors, missing answers and cut-off responses.
- Compare results by document type, model, blur and reasoning setting.
