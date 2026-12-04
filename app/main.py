def create_report(data_file_name: str, report_file_name: str) -> None:
    supply_total, buy_total = 0, 0

    with open(data_file_name, "r") as file_from:
        for line in file_from:
            operation, amount = line.strip().split(",")
            amount = int(amount)
            if operation == "supply":
                supply_total += amount
            elif operation == "buy":
                buy_total += amount

    with open(report_file_name, "w") as file_to:
        file_to.write(f"supply,{supply_total}\n")
        file_to.write(f"buy,{buy_total}\n")
        file_to.write(f"result,{supply_total - buy_total}\n")
