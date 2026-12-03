def create_report(data_file_name: str, report_file_name: str) -> None:
    with open(data_file_name, "r") as file:
        total = {
            "supply": 0,
            "buy": 0
        }
        for line in file:
            if not line.strip():
                continue
            operation_type, amount = line.strip().split(",")
            total[operation_type] += int(amount)
        result = total["supply"] - total["buy"]

    with open(report_file_name, "w") as file:
        file.write(f"supply,{total['supply']}\n")
        file.write(f"buy,{total['buy']}\n")
        file.write(f"result,{result}\n")
