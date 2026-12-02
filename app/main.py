def create_report(data_file_name: str, report_file_name: str) -> None:
    file_to_read = open(data_file_name, "r")

    supply = 0
    buy = 0

    for line in file_to_read:
        line = line.strip()
        if line:
            parts = line.split(",")
            if parts[0] == "supply":
                supply += int(parts[1])
            elif parts[0] == "buy":
                buy += int(parts[1])

    result = supply - buy

    i = open(report_file_name, "w")
    i.write(f"supply,{supply}\n")
    i.write(f"buy,{buy}\n")
    i.write(f"result,{result}\n")

    file_to_read.close()
    i.close()
