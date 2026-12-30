import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    sumply_total = 0
    buy_total = 0
    with open(data_file_name, "r", newline="") as data_file:
        reader = csv.reader(data_file)
        for row in reader:
            if not row:
                continue

            operation_type = row[0].strip()
            amount = int(row[1].strip())

            if operation_type == "supply":
                sumply_total += amount
            elif operation_type == "buy":
                buy_total += amount

    result = sumply_total - buy_total

    with open(report_file_name, "w", newline="") as report_file:
        writen = csv.writer(report_file)
        writen.writerow(["supply", sumply_total])
        writen.writerow(["buy", buy_total])
        writen.writerow(["result", result])
