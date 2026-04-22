import json

def get_claim(claim_id):
    with open("data/claims.json", "r") as f:
        data = json.load(f)

    for claim in data:
        if claim["claim_id"] == claim_id:
            return claim

    return None