def create_report(data_file_name: str, report_file_name: str) -> None:
    supply_total = 0
    buy_total = 0
    
    with open(data_file_name, "r", encoding="utf-8")as data_file:
        for line in data_file:
            stripped_line = line.strip()
            if not stripped_line:
                continue

            operation_type, amount = stripped_line.split(",")
            amount_value = int(amount)

            if operation_type == "supply":
                supply_total += amount_value
            elif operation_type == "buy":
                buy_total += amount_value

        result = supply_total - buy_total

        with open(report_file_name, "w", encoding="utf-8") as report_file:
            report_file.write(
                f"supply,{supply_total}\n"
                f"buy,{buy_total}\n"
                f"result,{result}\n"
            )
