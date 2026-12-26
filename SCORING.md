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
- An incomplete response: all expected fields and transaction cells score 0. Record the failure cause separately.

## Bank statement scoring — amounts
- Compare the exact monetary value using decimal arithmetic.
- Ignore formatting differences such as currency symbols, thousands separators and trailing decimal zeros: $1,234.50 and 1234.5 match.
- Preserve the sign: -100 and 100 do not match. Accounting parentheses indicate a negative amount where that convention applies.
- Do not convert currencies, round away discrepancies or calculate missing amounts.
- A printed zero is a value; a blank cell is null. They are not interchangeable.

## Bank statement scoring — transaction cells
- Score date, description, debit, credit and balance separately: up to five points per requested row.
- Match rows to the checked answer sheet in page order, then row order. Wrapped description lines belong to the same transaction.
- Use date, text and amount rules above for the corresponding cells.
- A value in the wrong row or column is incorrect, even if it appears elsewhere in the document.
- Missing requested rows: all their expected cells score 0.
- Only actual requested rows count; do not invent a second row where only one exists.
- Record extra/unrequested rows separately; they earn no points.

## ID scoring
- Seven fields; one point each, no partial credit within a field.
- Full name: match ignoring capitalization and extra spaces.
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
- Field accuracy: correct scored items divided by expected scored items.
- Keep each document type separate: its own scoring rules and accuracy, speed and cost results. Do not calculate a combined score across types.
- Scoring rules for all five document types are defined separately above. Preserve per-document scores.
- Speed: time to receive the complete answer.
- Cost: usage-based cost per document and experiment.
- Record preprocessing time separately.
- Record errors, missing answers and cut-off responses.
- Compare results by document type, model, blur and reasoning setting.
