import json
import random

def generate_claims(n=50):
    statuses = ["Pending", "Approved", "Rejected"]
    types = ["Health", "Vehicle", "Travel"]

    data = []

    for i in range(1, n+1):
        data.append({
            "claim_id": f"C{i:03}",
            "status": random.choice(statuses),
            "reason": "Processing",
            "amount": f"₹{random.randint(10000, 200000)}",
            "expected_time": f"{random.randint(1,10)} days",
            "type": random.choice(types)
        })

    with open("data/claims.json", "w") as f:
        json.dump(data, f, indent=2)