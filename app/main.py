import csv


def create_report(data_file_name: str, report_file_name: str) -> None:
    result_data_dict = {}
    data_file = open(data_file_name)
    for line in data_file.readlines():
        parts = line.split(",")
        if parts[0] not in result_data_dict:
            result_data_dict[parts[0]] = int(parts[1])
        else:
            result_data_dict[parts[0]] += int(parts[1])
    data_file.close()

    result_data_dict["result"] = (
        result_data_dict["supply"]
        - result_data_dict["buy"]
    )

    with open(
        report_file_name, "w", newline="", encoding="utf-8"
    ) as report_file:
        writer_tool = csv.writer(report_file)
        writer_tool.writerow(["supply", result_data_dict["supply"]])
        writer_tool.writerow(["buy", result_data_dict["buy"]])
        writer_tool.writerow(["result", result_data_dict["result"]])
