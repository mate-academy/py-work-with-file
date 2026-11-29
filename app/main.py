import os


def create_report(data_file_name: str, report_file_name: str) -> None:
    if not os.path.exists(data_file_name):
        return
    with open(data_file_name, "r") as data_file:
        with open(report_file_name, "w") as report_file:
            res = {}
            for line in data_file:
                clean = line.strip()
                if clean:
                    name, value = clean.split(",")
                    if name not in res:
                        res[name] = int(value)
                    else:
                        res[name] += int(value)
            if "supply" in res and "buy" in res:
                res["result"] = res["supply"] - res["buy"]
                report_file.write(f"supply,{res['supply']}\n")
                report_file.write(f"buy,{res['buy']}\n")
                report_file.write(f"result,{res['result']}\n")
