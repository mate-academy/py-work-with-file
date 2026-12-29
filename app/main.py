import csv

def create_report(data_file_name: str, report_file_name: str) -> None:
    totals = {"supply": 0, "buy": 0}

    with open(data_file_name, newline='') as csvfile:
        for row in csv.reader(data_file):
            if not row:
                continue
            operation, amount = row
            totals[operation] += int(amount)

    with open(report_file_name, 'w', newline='') as csvfile:
        report_file.write(
            f"supply,{totals['supply']}\n"
            f"buy,{totals['buy']}\n"
            f"result,{totals['supply'] - totals['buy']}\n"
        )
