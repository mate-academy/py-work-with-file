import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    supply = 0
    buy = 0
    with open(
            data_file_name, mode="r", encoding="utf-8", newline=""
    ) as data_file:
        reader = csv.reader(data_file, delimiter=",")
        for row in reader:
            if not row or len(row) < 2:
                continue
            operation_type = row[0].strip()
            amount = int(row[1].strip())

            if operation_type == "supply":
                supply += amount
            elif operation_type == "buy":
                buy += amount
    result = supply - buy

    with open(
            report_file_name, mode="w", encoding="utf-8", newline=""
    ) as report_file:
        writer = csv.writer(report_file, delimiter=",")
        writer.writerow(["supply", supply])
        writer.writerow(["buy", buy])
        writer.writerow(["result", result])
