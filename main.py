# Suspicious Transactions - Case #001

threshold = 10000
findings = dict(high_value = [], missing_amount = [])

transactions = [
    {"transaction_id": 1, "vendor": "Staples", "amount": 245},
    { "transaction_id": 2, "vendor": "AWS", "amount": 1850},
    {"transaction_id": 3,  "vendor": "Northstar Consulting", "amount": 14750},
    {"transaction_id": 4, "vendor": "FedEx", "amount": 389},
    {"transaction_id": 5, "vendor": "Acme Services", "amount": 22400},
    {"transaction_id": 6, "vendor": "Mystery Vendor"},
    {"transaction_id": 7, "vendor": "Unknown Services", "amount": 10000}
]

num_of_transactions_reviewed = len(transactions)

for transaction in transactions:
    amount = transaction.get("amount")
    if amount is None:
        findings["missing_amount"].append(transaction)

    elif amount > threshold:
        findings["high_value"].append(transaction)

num_of_high_value_findings = len(findings["high_value"])
num_of_missing_amount_findings = len(findings["missing_amount"])

print("--- CASE #001 FINDINGS ---")
print("-" *40)
print(f"Transactions Reviewed: {num_of_transactions_reviewed}")

print("-" *40)
print(f'High Value Findings: {num_of_high_value_findings}')
for high_value in findings["high_value"]:
    amount = high_value.get("amount")
    print(f' - ID {high_value.get("transaction_id")} | {high_value.get("vendor")} | ${amount:,.2f}')

print("-" *40)
print(f'Missing Amount Findings: {num_of_missing_amount_findings}')
for missing_value in findings["missing_amount"]:
    print(f'- ID {missing_value.get("transaction_id")} | {missing_value.get("vendor")} | Amount Missing')
