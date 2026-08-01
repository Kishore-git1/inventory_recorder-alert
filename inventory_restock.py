import csv

input_file = "stock.csv"
output_file = "restock_report.csv"

restock_items = []

try:
    with open(input_file, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                item_name = row["item_name"]
                current_quantity = int(row["current_quantity"])
                reorder_threshold = int(row["reorder_threshold"])

                if current_quantity <= reorder_threshold:

                    if current_quantity < reorder_threshold * 0.25:
                        priority = "Critical"
                    else:
                        priority = "Low"

                    reorder_quantity = reorder_threshold - current_quantity

                    restock_items.append({
                        "Item Name": item_name,
                        "Current Quantity": current_quantity,
                        "Reorder Threshold": reorder_threshold,
                        "Priority": priority,
                        "Reorder Quantity": reorder_quantity
                    })

            except (ValueError, KeyError):
                print("Skipped invalid row:", row)

except FileNotFoundError:
    print("stock.csv file not found.")
    exit()

print("\nRESTOCK REPORT")
print("-" * 60)

for item in restock_items:
    print(
        f"{item['Item Name']} | "
        f"Current: {item['Current Quantity']} | "
        f"Threshold: {item['Reorder Threshold']} | "
        f"Priority: {item['Priority']} | "
        f"Reorder Qty: {item['Reorder Quantity']}"
    )

with open(output_file, "w", newline="") as file:
    fieldnames = [
        "Item Name",
        "Current Quantity",
        "Reorder Threshold",
        "Priority",
        "Reorder Quantity"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(restock_items)

print("\nReport exported successfully to restock_report.csv")