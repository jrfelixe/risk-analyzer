import csv
import sys


def main():
    with open("inventory_data.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        required_columns = {"product_id", "category", "stock_level", "reorder_threshold"}
        missing_columns = required_columns - set(reader.fieldnames or [])
        if missing_columns:
            raise ValueError(f"Missing required CSV columns: {', '.join(sorted(missing_columns))}")

        for row_number, row in enumerate(reader, start=2):
            stock_level = (row["stock_level"] or "").strip()
            if not stock_level:
                print(f"Skipping row {row_number}: stock_level is blank.", file=sys.stderr)
                continue

            try:
                stock_level = int(stock_level)
            except ValueError:
                print(
                    f"Skipping row {row_number}: stock_level is not an integer.",
                    file=sys.stderr,
                )
                continue

            if stock_level < 0:
                print(f"Skipping row {row_number}: stock_level is negative.", file=sys.stderr)
                continue

            reorder_threshold = (row["reorder_threshold"] or "").strip()
            try:
                reorder_threshold = int(reorder_threshold)
            except ValueError:
                print(
                    f"Skipping row {row_number}: reorder_threshold is not an integer.",
                    file=sys.stderr,
                )
                continue

            if stock_level < reorder_threshold:
                print(f"{row['product_id']}, {row['category']}")


if __name__ == "__main__":
    main()