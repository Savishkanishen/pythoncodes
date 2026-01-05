import time 
import hashlib

#data for the block

index = 0 
timestamp = time.time()
data = "this is the first block"
previous_hash = "0"

block_content = f"{index}{timestamp}{data}{previous_hash}"

#hash using sha256
block_hash = hashlib.sha256(block_content.encode()).hexdigest()


print("Block Content:")
print("Index:", index)
print("Timestamp:", timestamp)
print("Data:", data)
print("Previous Hash:", previous_hash)
print("Block Hash:", block_hash)
print ("-" * 40)

#---block1---
index1 = 1 
timestamp1 = time.time()
data1 = "this is the second block"
previous_hash1 = block_hash

block_content1 = f"{index}{timestamp1}{data}{previous_hash1}"
block_hash1 = hashlib.sha256(block_content1.encode()).hexdigest()

print("Block Content:1")

print("Index:1 :", index1)
print("Timestamp:1 :", timestamp1)
print("Data:1 :", data1)
print("Previous Hash :", previous_hash1)
print("Block Hash:1 :", block_hash)
print ("-" * 40)