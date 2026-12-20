def create_report(data_file_name: str ,report_file_name: str) -> None :
    file_to_read = open(data_file_name, "r")
    file_to_write = open(report_file_name, "w")

    temp_dict = {"supply":0,"buy":0}

    for row in file_to_read.readlines():
        type_of_op , amount_of_op = row.split(",")
        amount_of_op = int(amount_of_op)
        if type_of_op and amount_of_op:
            temp_dict[type_of_op] += amount_of_op

    temp_dict["result"] = temp_dict["supply"] - temp_dict["buy"]

    for key, value in temp_dict.items():
        file_to_write.write(f"{key},{value}\n")

    file_to_read.close()
    file_to_write.close()
