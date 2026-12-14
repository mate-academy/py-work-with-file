def create_report(data_file_name: str, report_file_name: str) -> None:
    result = {}
    with open(data_file_name, "r") as file:
        for line in file:
            line = line.strip()
            compare_line = line.split(",")
            if result.get(compare_line[0]) is None:
                result[compare_line[0]] = int(compare_line[1])
            else:
                result[compare_line[0]] += int(compare_line[1])

    result["result"] = result["supply"] - result["buy"]

    with open(report_file_name, "w") as res_file:
        res_file.write(f"supply,{result['supply']}\n")
        res_file.write(f"buy,{result['buy']}\n")
        res_file.write(f"result,{result['result']}\n")
