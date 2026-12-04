def create_report(data_file_name: str, report_file_name: str) -> None:
    supply_total = 0
    buy_total = 0

    with open(data_file_name, "r", encoding="utf-8") as data_file:
        for line in data_file:
            clean_line = line.strip()
            if not clean_line:
                continue

            operation, amount = clean_line.split(",")
            if operation == "supply":
                supply_total += int(amount)
            elif operation == "buy":
                buy_total += int(amount)

    result = supply_total - buy_total

    with open(report_file_name, "w", encoding="utf-8") as report_file:
        report_file.write(
            f"supply,{supply_total}\n"
            f"buy,{buy_total}\n"
            f"result,{result}\n"
        )
