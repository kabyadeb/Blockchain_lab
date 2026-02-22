import hashlib

# SHA256 function
def hash256(data):
    return hashlib.sha256(data.encode()).hexdigest()

# Build Merkle Tree and return root
def merkle_tree(transactions):
    current_level = [hash256(tx) for tx in transactions]

    print("\n---- Leaf Hashes ----")
    for h in current_level:
        print(h)

    while len(current_level) > 1:
        if len(current_level) % 2 != 0:
            current_level.append(current_level[-1])

        next_level = []

        print("\n---- Next Level ----")
        for i in range(0, len(current_level), 2):
            combined = current_level[i] + current_level[i+1]
            new_hash = hash256(combined)
            print(new_hash)
            next_level.append(new_hash)

        current_level = next_level

    return current_level[0]


# Generate membership proof (simple version)
def prove_membership(tx, transactions):
    if tx in transactions:
        print("\nTransaction EXISTS in the Merkle Tree")
    else:
        print("\nTransaction DOES NOT EXIST")


# ------------------ MAIN ------------------

transactions = ["hmm", "ok", "thik achi", "jai", "eitoh jai"]

root = merkle_tree(transactions)

print("\nMerkle Root:", root)

# Membership Test
prove_membership("ok", transactions)

# Non-membership Test
prove_membership("hello", transactions)