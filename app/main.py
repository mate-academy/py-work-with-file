def create_report(
    data_file_name: str, report_file_name: str
) -> None:
    totals = {"supply": 0, "buy": 0}
    with open(data_file_name, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 2:
                totals[parts[0]] += int(parts[1])
    with open(report_file_name, "w", encoding="utf-8") as file:
        file.write(f"supply,{totals['supply']}\n")
        file.write(f"buy,{totals['buy']}\n")
        file.write(f"result,{totals['supply'] - totals['buy']}\n")
