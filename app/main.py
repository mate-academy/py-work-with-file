import csv


def create_report(input_path: str, output_path: str) -> None:
    totals = {"supply": 0, "buy": 0}
    with open(input_path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            totals[row["type"]] += int(row["amount"])
    with open(output_path, "w", newline="", encoding="utf-8") as file:
        file.write(f"supply,{totals['supply']}\n")
        file.write(f"buy,{totals['buy']}\n")
        file.write(f"result,{totals['supply'] - totals['buy']}\n")
