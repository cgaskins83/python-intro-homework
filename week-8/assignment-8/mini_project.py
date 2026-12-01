import csv

file_path = "data/messy_data.csv"
rows_attempted = 0
clean_rows = []
skipped_rows = []

try:
    with open(file_path , "r", newline="") as file: 
        reader = csv.DictReader(file)

        for row_num, row in enumerate(reader, start=1):
            rows_attempted += 1

            if None in row: 
                skipped_rows.append(f"Row {row_num}: extra column detected - skipped")
                continue 
            
            try: 
                name = row["name"]
                category = row["category"]
                item_amount = row["amount"]

                if item_amount is None: 
                    item_amount = ""
                else: 
                    item_amount = item_amount.strip()

                amount = float(item_amount)    

                if name is None or category is None or not name.strip() or not category.strip():
                    skipped_rows.append(f"Row {row_num}: missing name or category - skipped")
                    continue

                name = name.strip()
                category = category.strip()
            except ValueError: 
                    skipped_rows.append(f"Row {row_num}: ValueError - could not convert '{item_amount}' to float")
            except KeyError as e: 
                    skipped_rows.append(f"Row {row_num}: KeyError - missing column {e}")
            else: 
                clean_rows.append({
                    "name": name, 
                    "category": category,
                    "amount": amount,
                })      

except FileNotFoundError:
        print(f"Your file {file_path} was not found.")
     
else:
    print("=== CSV Report ===")
    print(f"Rows attempted: {rows_attempted:>3}")
    print(f"Rows parsed:    {len(clean_rows):>3}")
    print(f"Rows skipped:   {len(skipped_rows):>3}")

    print("\nSkipped rows:")
    for msg in skipped_rows:
        print(f"  {msg}")

    print("\nClean data:")
    for item in clean_rows:
        print(f"  {item['name']} | {item['category']} | ${item['amount']:.2f}")