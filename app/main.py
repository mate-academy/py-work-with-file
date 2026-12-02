import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    totals = {"supply": 0, "buy": 0}
    with open(data_file_name, encoding="utf-8", newline="") as data_file:
        for row in csv.reader(data_file):
            if row:
                operation, amount = row
                totals[operation] += int(amount)

    result = totals["supply"] - totals["buy"]
    with open(
        report_file_name, "w", encoding="utf-8", newline=""
    ) as report_file:
        writer = csv.writer(report_file, lineterminator="\n")
        writer.writerows(totals.items())
        writer.writerow(("result", result))
