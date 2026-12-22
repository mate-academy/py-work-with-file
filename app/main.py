def create_report(data_file_name: str, report_file_name: str) -> None:

    with open(data_file_name, "r") as source_file:
        report = {"supply": 0, "buy": 0}

        for line in source_file:
            key, value = line.strip().split(",")
            report[key] = report.get(key, 0) + int(value)

        report["result"] = report["supply"] - report["buy"]

        with open(report_file_name, "w") as output_file:
            for line in report:
                output_file.write(f"{line},{report[line]}" + "\n")
