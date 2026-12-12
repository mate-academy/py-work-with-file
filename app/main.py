def create_report(data_file_name: str, report_file_name: str) -> None:
    file_open = open(data_file_name)
    file_report = open(report_file_name, "w")

    data = dict()
    for line in file_open:
        if line:
            name, value = line.split(",")
            data[name] = data.get(name, 0) + int(value)
    file_open.close()

    file_report.write(f'supply,{data["supply"]}\n')
    file_report.write(f'buy,{data["buy"]}\n')

    result = data["supply"] - data["buy"]
    file_report.write(f"result,{result}\n")
    file_report.close()
