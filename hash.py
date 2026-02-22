import hashlib

data = "tmr name ki?"

# Generate hashes
hash_ob256 = hashlib.sha256(data.encode()).hexdigest()
hash_ob512 = hashlib.sha512(data.encode()).hexdigest()

print("SHA-256:", hash_ob256)
print("Length:", len(hash_ob256), "characters")
print("----------------------")

print("SHA-512:", hash_ob512)
print("Length:", len(hash_ob512), "characters")
print("----------------------")

# Check bit size
if len(hash_ob256) == 64:
    print("SHA-256 is 256 bits (64 hex characters)")

if len(hash_ob512) == 128:
    print("SHA-512 is 512 bits (128 hex characters)")