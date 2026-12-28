# Club Member Sorter (Backend Practical)

A simple Python command-line program that reads club member details from a CSV file and sorts members by batch year, then alphabetically by name.

## Files
- `member_sorter.py` — main Python program
- `members.csv` — sample input data

## CSV format
The input CSV must contain two columns:

```csv
name,batch_year
Aarav Sharma,2025
Priya Verma,2024
```

## Requirements
- Python 3.8 or newer
- No external libraries are required.

## How to run

1. Open Terminal in this folder.
2. Run:

```bash
python3 member_sorter.py members.csv
```

3. To also save the sorted result to a new CSV file:

```bash
python3 member_sorter.py members.csv --output sorted_members.csv
```

## Sorting logic
The program sorts:
1. By `batch_year` in ascending order (earliest batch first).
2. By member name alphabetically when two members have the same batch year.

## Example output

```text
SORTED CLUB MEMBERS
-------------------
Ananya Singh - Batch 2023
Kabir Mehta - Batch 2024
Priya Verma - Batch 2024
Aarav Sharma - Batch 2025
Rohan Patel - Batch 2025
```

## Error handling
- Reports a clear error if the input file cannot be opened.
- Checks that the required CSV columns exist.
- Skips rows with missing names, missing years, or non-numeric batch years.