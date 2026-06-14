# no. 1-2
print(3 + 4)
print(3 - 4)
print(3 * 4)
print(3 % 4)
print(3 / 4)
print(3 ** 4)
print(3 // 4)

print('------------------------')

# no. 3
a = "Rafif", "Hernawan", "Indonesia", "I am enjoying 30 days python"
print(a)

print('------------------------')
#  no. 4
print(type(10))
print(type(9.8))
print(type(9.8))
print(type(3.14))
print(type(4 - 4j))
print(type(('asabeneh', 'python'))) #tuple
print(type("Rafif"))
print(type({"Hernawan", 15}))
print(type(["Indonesia", 15]))

print('------------------------')

# Level 3
# Write differents data types
print(type(10)) # integer
print(type(5.5)) # float
print(type(1 + 4j)) # complex
print(type('rafif')) # string
print(type({'Name':'Rafif'})) # dictionary
print(type(["Rafif", "Indonesia"])) # list
print(type({"Rafif", "Indonesia"})) # set
print(type(("Rafif", "Indonesia"))) # tuple
print(type(True)) # Boolean

print('------------------------')

x1 = int(input("x1: "))
y1 = int(input("y1: "))
x2 = int(input("x2: "))
y2 = int(input("y2: "))

# (2, 3) dan (10, 8)

x = x2 - x1
if x < 0:
    x = x*-1

y = y2 - y1
if y < 0:
    y = y*-1

distanceMentah = x**2 + y**2
distanceMatang = distanceMentah**0.5
print(distanceMatang)