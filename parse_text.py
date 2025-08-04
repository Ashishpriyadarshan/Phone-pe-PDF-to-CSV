import re
import json

def parse_transaction_text(text_file_path):
    with open(text_file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    transactions = []

    for i in range(len(lines)):
        line = lines[i].strip()

        # Match line like: Jul 31, 2025 Paid to Amrut omfed DEBIT ₹90
        if re.match(r"^[A-Za-z]{3} \d{2}, \d{4} Paid to .* (DEBIT|CREDIT) ₹\d+", line):
            parts = line.split("Paid to")
            date_part = parts[0].strip()
            rest = parts[1].strip()

            merchant_part, txn_type_amt = rest.rsplit(" ", 2)[0], rest.rsplit(" ", 2)[1:]

            current_txn = {
                "date": date_part,
                "merchant": merchant_part.strip(),
                "type": txn_type_amt[0],
                "amount": txn_type_amt[1].replace("₹", "").strip(),
                "time": "",
                "transaction_id": "",
                "utr": "",
                "paid_by": ""
            }

            # 👉 Handle line that may contain both time + transaction_id
            if i + 1 < len(lines):
                line2 = lines[i+1].strip()
                if "Transaction ID" in line2:
                    # Extract both
                    time_match = re.search(r"\d{2}:\d{2} (am|pm)", line2)
                    txn_id_match = re.search(r"Transaction ID\s+(\w+)", line2)

                    if time_match:
                        current_txn["time"] = time_match.group()
                    if txn_id_match:
                        current_txn["transaction_id"] = txn_id_match.group(1)
                else:
                    current_txn["time"] = line2

            # Line 3 – UTR No.
            if i + 2 < len(lines) and "UTR No." in lines[i+2]:
                current_txn["utr"] = lines[i+2].strip().split()[-1]

            # Line 4 – Paid By
            if i + 3 < len(lines) and "Paid by" in lines[i+3]:
                current_txn["paid_by"] = lines[i+3].strip().replace("Paid by", "").strip()

            transactions.append(current_txn)

    return transactions
