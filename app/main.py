def create_report(data_file_name: str, report_file_name: str) -> None:
    totals = {"supply": 0, "buy": 0}

    with open(data_file_name, "r") as data_file:
        for line in data_file:
            if line.strip():
                operation_type, amount = line.strip().split(",")
                totals[operation_type] += int(amount)

    totals["result"] = totals["supply"] - totals["buy"]

    with open(report_file_name, "w") as report_file:
        for operation_type, amount in totals.items():
            report_file.write(f"{operation_type},{amount}\n")
