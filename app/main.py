def create_report(data_file_name: str, report_file_name: str) -> None:
    report_info = {}
    with (open(data_file_name, "r") as data_file):
        for line in data_file.readlines():
            # print(line)
            # print(line[1:line.find(",")])
            # print(line[line.find(",")+1:(len(line)-2)])
            if line[0:line.find(",")] not in report_info:
                try:
                    report_info[line[0:line.find(",")]] = int(
                        line[line.find(",") + 1:(len(line) - 1)]
                    )
                except ValueError:
                    continue
            elif line[0:line.find(",")] in report_info:
                try:
                    report_info[line[0:line.find(",")]] += int(
                        line[line.find(",") + 1:(len(line) - 1)]
                    )
                except ValueError:
                    continue
            # return report_info
        report_info["result"] = report_info["supply"] - report_info["buy"]

    with open(report_file_name, "w") as report_file:
        report_file.write(f"supply,{report_info['supply']}\n")
        report_file.write(f"buy,{report_info['buy']}\n")
        report_file.write(f"result,{report_info['result']}\n")
