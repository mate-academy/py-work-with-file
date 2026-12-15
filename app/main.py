def create_report(data_file_name: str, report_file_name: str) -> None:
    file_dict = []
    result_dict_for_file = {}
    with open(data_file_name, "r") as file_read:
        for line in file_read:
            file_dict.append(line.strip().split(","))
    for dict_line in file_dict:
        if dict_line[0] in result_dict_for_file:
            result_dict_for_file[dict_line[0]] += int(dict_line[1])
        else:
            result_dict_for_file[dict_line[0]] = int(dict_line[1])
    result_dict_for_file["result"] = (
        result_dict_for_file["supply"] - result_dict_for_file["buy"]
    )
    with open(report_file_name, "w") as file_write:
        file_write.write(
            f"supply,{result_dict_for_file['supply']}\n"
            f"buy,{result_dict_for_file['buy']}\n"
            f"result,{result_dict_for_file['result']}\n"
        )
