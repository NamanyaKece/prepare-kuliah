'''
store_items = ["notebook", "backpack", "laptop", "jacket", "mug"]

print("Starting bookstore inventory scan...")

# 1. Create a counter variable before the loop starts
scanned_count = 0

for i in store_items:
    if i == "laptop":
        print('Found the laptop! Stopping scan.')
        break
    
    print("Scanning:", i)
    # 2. Increment the counter for each item scanned
    scanned_count = scanned_count + 1

# 3. Print the final count outside the loop
print("Total items checked before finding the laptop:", scanned_count)
'''
'''
lab_group = ['Ab', 'Dewi', 'Budi', 'Charlie']

target = "Budi"

if target in lab_group:
    position = lab_group.index(target)
    print(f"Found at index: {position}")
else:
    print(f"Alert: {target} is not in this group!")
'''

lab_group = ['Ab', 'Dewi', 'Budi', 'Charlie']

target = "Eko"

if target in lab_group:
    position = lab_group.index(target)
    print(f"Found at index: {position}")
else:
    print(f"Alert: {target} is not in this group!")
    