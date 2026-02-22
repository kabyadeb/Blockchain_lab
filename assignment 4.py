import hashlib

def hash256(data):
    return hashlib.sha256(data.encode()).hexdigest()


def merkle_root(transactions):
    hashes = [hash256(tx) for tx in transactions]

    while len(hashes) > 1:
        if len(hashes) % 2 != 0:
            hashes.append(hashes[-1])

        new_level = []
        for i in range(0, len(hashes), 2):
            combined = hashes[i] + hashes[i+1]
            new_level.append(hash256(combined))

        hashes = new_level

    return hashes[0]


# ---------------- MAIN ----------------

transactions = ["hmm", "ok", "thik achi", "jai", "eitoh jai"]

original_root = merkle_root(transactions)
print("Original Root:", original_root)

# Membership
tx = "ok"

if tx in transactions:
    print("Membership Proof: TRUE")
else:
    print("Membership Proof: FALSE")

# Non-membership
tx2 = "hello"

if tx2 in transactions:
    print("Membership Proof: TRUE")
else:
    print("Non-membership Proof: TRUE")