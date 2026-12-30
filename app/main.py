def create_report(data_file_name: str, report_file_name: str) -> None:
    supply_total = 0
    buy_total = 0

    with open(data_file_name, "r", encoding="utf-8") as data_file:
        for line in data_file:
            cleaned = line.strip()
            if not cleaned:
                continue

            operation, amount = cleaned.split(",")
            operation = operation.strip()
            value = int(amount.strip())

            if operation == "supply":
                supply_total += value
            elif operation == "buy":
                buy_total += value

    result_total = supply_total - buy_total
    report_lines = [
        f"supply,{supply_total}\n",
        f"buy,{buy_total}\n",
        f"result,{result_total}\n",
    ]

    with open(report_file_name, "w", encoding="utf-8") as report_file:
        report_file.writelines(report_lines)
