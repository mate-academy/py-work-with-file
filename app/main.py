import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    supply = 0
    buy = 0
    with open(data_file_name, "r", newline="") as csvfile:
        for line in csvfile:
            parts = line.strip().split(",")
            if not parts[0]:
                continue
            if parts[0] == "supply":
                supply += int(parts[1])
            if parts[0] == "buy":
                buy += int(parts[1])
    result = supply - buy
    with open(report_file_name, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["supply", supply])
        writer.writerow(["buy", buy])
        writer.writerow(["result", result])
