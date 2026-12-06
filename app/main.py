def create_report(data_file_name: str, report_file_name: str) -> None:
    from_file = open(data_file_name, "r")

    report = {}
    for line in from_file:
        data_line = line.split(",")
        if len(data_line) != 2:
            continue
        if data_line[0] in report:
            report[data_line[0]] += int(data_line[1])
        else:
            report[data_line[0]] = int(data_line[1])
    from_file.close()

    supply = report["supply"]
    buy = report["buy"]

    to_file = open(report_file_name, "w")
    to_file.write(f"supply,{supply}\n")
    to_file.write(f"buy,{buy}\n")
    result = supply - buy
    to_file.write(f"result,{result}\n")
    to_file.close()
