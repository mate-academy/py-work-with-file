def create_report(data_file_name: str, report_file_name: str) -> None:
    read_file = open(data_file_name)
    write_file = open(report_file_name, "a")
    lines = [line for line in read_file]
    total_suply_value = sum([int(line.split(",")[1])
                             for line in lines
                             if line.count("supply") > 0])
    total_buy_value = sum([int(line.split(",")[1])
                           for line in lines
                           if line.count("buy") > 0])
    read_file.close()

    write_file.write(f"supply,{total_suply_value}\n")
    write_file.write(f"buy,{total_buy_value}\n")
    write_file.write(f"result,{total_suply_value - total_buy_value}\n")

    write_file.close()
