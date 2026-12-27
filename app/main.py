import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    totals = {"supply": 0, "buy": 0}

    with open(data_file_name, newline="", encoding="utf-8") as data_file:
        for row in csv.reader(data_file):
            if not row:
                continue

            operation, amount = row
            totals[operation] += int(amount)

    supply = totals["supply"]
    buy = totals["buy"]

    with open(report_file_name, "w", encoding="utf-8") as report_file:
        report_file.write(
            f"supply,{supply}\n"
            f"buy,{buy}\n"
            f"result,{supply - buy}\n"
        )
