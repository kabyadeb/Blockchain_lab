import hashlib

def sha256(data):
    return hashlib.sha256(data.encode()).hexdigest()

# Build Merkle Tree and return the root hash
def build_merkle_tree(data_blocks):
    if len(data_blocks) == 0:
        return None

    layer = [sha256(block) for block in data_blocks]

    while len(layer) > 1:
        new_layer = []
        if len(layer) % 2 == 1:  # duplicate last element if odd
            layer.append(layer[-1])
        for i in range(0, len(layer), 2):
            combined_hash = sha256(layer[i] + layer[i+1])
            new_layer.append(combined_hash)
        layer = new_layer

    return layer[0]

# Verify if a data block has been tampered
def verify_data_block(data_block, all_blocks, original_root):
    temp_blocks = all_blocks.copy()
    # Replace the original block with the provided one
    try:
        index = temp_blocks.index(data_block)
    except ValueError:
        return False  # block not found
    temp_blocks[index] = data_block
    new_root = build_merkle_tree(temp_blocks)
    return new_root == original_root

# ------------------------ Main Program ------------------------ #
input_file = "input.txt"
output_file = "output.txt"

# Read data blocks from file
with open(input_file, 'r') as f:
    data_blocks = [line.strip() for line in f if line.strip()]

# Build Merkle Tree
merkle_root = build_merkle_tree(data_blocks)

# Output Merkle Root
output_lines = [f"Original Merkle Root: {merkle_root}\n"]

# Ask user for a block to verify
print("Data blocks in file:")
for i, block in enumerate(data_blocks):
    print(f"{i+1}: {block}")
print("\nEnter the number of the block you want to verify/tamper:")
block_index = int(input()) - 1

print("Enter new value (or same to check untampered):")
new_value = input().strip()

# Replace the block temporarily and verify
tampered_blocks = data_blocks.copy()
tampered_blocks[block_index] = new_value
new_root = build_merkle_tree(tampered_blocks)

if new_root == merkle_root:
    result = "Block is untampered ✅"
else:
    result = "Block has been tampered ❌"

# Prepare output
output_lines.append(f"Block {block_index+1} verification result: {result}\n")
output_lines.append(f"New Merkle Root: {new_root}\n")

# Print to terminal
for line in output_lines:
    print(line, end='')

# Write to output file
with open(output_file, 'w') as f:
    f.writelines(output_lines)

print(f"\nResults saved to {output_file}")