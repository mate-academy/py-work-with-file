def create_report(data_file_name: str, report_file_name: str) -> None:
    totals = {"supply": 0, "buy": 0}

    with open(data_file_name) as data_file:
        for line in data_file:
            parts = line.strip().split(",")
            if len(parts) < 2:
                continue
            operation = next(part for part in parts if part in totals)
            amount = int(next(part for part in parts if part.isdigit()))
            totals[operation] += amount

    result = totals["supply"] - totals["buy"]

    with open(report_file_name, "w") as report_file:
        report_file.write(
            f"supply,{totals['supply']}\n"
            f"buy,{totals['buy']}\n"
            f"result,{result}\n"
        )
