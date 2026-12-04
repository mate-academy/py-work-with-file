import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    with open(data_file_name, newline="") as file:
        reader = csv.reader(file)
        total_supply = 0
        total_buy = 0
        for option, amount in reader:
            if option == "supply":
                total_supply += int(amount)
            elif option == "buy":
                total_buy += int(amount)

    data = [["supply", total_supply],
            ["buy", total_buy],
            ["result", total_supply - total_buy]]

    with open(report_file_name, mode="w", newline="",
              encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(data)
