def create_report(input_path: str, output_path: str) -> None:
    totals = {"supply": 0, "buy": 0}
    with open(input_path, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(",")
            if len(parts) == 3:
                totals[parts[2]] += int(parts[1])
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(f"supply,{totals['supply']}\n")
        file.write(f"buy,{totals['buy']}\n")
        file.write(f"result,{totals['supply'] - totals['buy']}\n")
