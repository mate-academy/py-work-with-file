def create_report(data_file_name: str, report_file_name: str) -> None:
    with open(data_file_name, "r") as file:
        total_supply = 0
        total_buy = 0
        for line in file:
            line = line.strip()
            if not line:
                continue
            data = line.split(",")
            operation = data[0]
            amount = int(data[1])
            if operation == "supply":
                total_supply += amount
            elif operation == "buy":
                total_buy += amount
    result = total_supply - total_buy

    with open(report_file_name, "w") as report:
        report.write(f"supply,{total_supply}\n")
        report.write(f"buy,{total_buy}\n")
        report.write(f"result,{result}\n")
