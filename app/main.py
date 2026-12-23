import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    totals = {"supply": 0, "buy": 0}
    with open(data_file_name, newline="") as data_file:
        for row in csv.reader(data_file):
            if row:
                operation, amount = row
                totals[operation] += int(amount)

    with open(report_file_name, "w", newline="") as report_file:
        writer = csv.writer(report_file, lineterminator="\n")
        writer.writerows(totals.items())
        writer.writerow(["result", totals["supply"] - totals["buy"]])
