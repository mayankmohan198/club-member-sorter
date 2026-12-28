import csv
import argparse
from pathlib import Path


def load_members(csv_file):
    """Read member names and batch years from a CSV file."""
    members = []

    with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_columns = {"name", "batch_year"}
        if not reader.fieldnames or not required_columns.issubset(
            {column.strip().lower() for column in reader.fieldnames}
        ):
            raise ValueError("CSV must contain these columns: name, batch_year")

        # Map column names without depending on capitalization or spaces.
        column_map = {column.strip().lower(): column for column in reader.fieldnames}

        for row_number, row in enumerate(reader, start=2):
            name = (row.get(column_map["name"]) or "").strip()
            year_text = (row.get(column_map["batch_year"]) or "").strip()

            if not name or not year_text:
                print(f"Skipping row {row_number}: name or batch_year is missing.")
                continue

            try:
                batch_year = int(year_text)
            except ValueError:
                print(f"Skipping row {row_number}: batch_year must be a number.")
                continue

            members.append({"name": name, "batch_year": batch_year})

    return members


def main():
    parser = argparse.ArgumentParser(
        description="Sort club members by batch year and then by name."
    )
    parser.add_argument("input_csv", help="Path to the members CSV file")
    parser.add_argument(
        "-o", "--output",
        help="Optional output CSV file (for example: sorted_members.csv)"
    )
    args = parser.parse_args()

    try:
        members = load_members(args.input_csv)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

        members.sort(key=lambda member: (member["batch_year"], member["name"].casefold()))

    print("\nSORTED CLUB MEMBERS")
    print("-------------------")
    for member in members:
        print(f'{member["name"]} - Batch {member["batch_year"]}')

    if args.output:
        with open(args.output, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "batch_year"])
            writer.writeheader()
            writer.writerows(members)
        print(f"\nSaved sorted members to: {args.output}")


if __name__ == "__main__":
    main()