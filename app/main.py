def create_report(
    data_file_name: str,
    report_file_name: str,
) -> None:
    last_data = {
        "supply": 0,
        "buy": 0,
    }

    with open(data_file_name, "r") as file:
        for line in file:
            if not line.strip():
                continue

            cut_line = line.split(",")

            key = cut_line[0]
            value = int(cut_line[1])

            last_data[key] += value

    last_data["result"] = last_data["supply"] - last_data["buy"]

    with open(report_file_name, "w") as file:
        for key, value in last_data.items():
            file.write(f"{key},{value}\n")
