
my_age = 17
my_height = 165.5
a = 10+1j

sisi_segitiga = float(input("Panjang sisi segitiga: "))
tinggi_segitiga = float(input("Tinggi segitiga: "))
luas_segitiga = 0.5 * sisi_segitiga * tinggi_segitiga
print(f"Luas segitiga adalah: {luas_segitiga}")

sisi1_segitiga, sisi2_segitiga, sisi3_segitiga = float(input("sisi 1: ")), float(input("sisi 2:")), float(input("sisi 3:"))
keliling_segitiga = sisi1_segitiga + sisi2_segitiga + sisi3_segitiga
print(f"Keliling segitiganya adalah: {keliling_segitiga}")

panjang_persegipanjang = float(input("Panjang persegi panjang: "))
lebar_persegipanjang = float(input("Lebar persegi panjang: "))
luas_persegipanjang = panjang_persegipanjang * lebar_persegipanjang
keliling_persegipanjang = 2 * (panjang_persegipanjang + lebar_persegipanjang)
print(f"Luas persegi panjang: {luas_persegipanjang}")
print(f"Keliling persegi panjang: {keliling_persegipanjang}")

jari_lingkaran = float(input("Jari-jari lingkaran: "))
luas_lingkaran = 3.14 * jari_lingkaran**2
keliling_lingkaran = 3.14 * 2 * jari_lingkaran
print(f"Luas lingkaran: {luas_lingkaran}")
print(f"Keliling lingkaran: {keliling_lingkaran}")

# Calculate the slope, x-intercept and y-intercept of y = 2x -2
line = "2x-2"
slope1 = 2
print("slope: ", 2)
print("x-intercept: ", 1)
print("y intercept:", -2)

# Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
x1, y1, x2, y2 = 2, 2, 6, 10
slope2 = (y2 - y1) / (x2 - x1)
print("slope:", slope2)
distance = ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
print("distance", distance)

print("Comparison:", float(slope2) / float(slope1))

# Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values
# and figure out at what x value y is going to be 0.
# x = -3
# y = x**2 + 6*x + 9
# print(y)

for x in range(-10, 11):
    y = x**2 + 6*x + 9
    if y == 0:
        print("AAAAAAAAAAAAA", x)
        break
    else:
        print("Solution for x not found")


print(len("python"))
print(len("dragon"))
print(len("python") != len("dragon"))

print(("on" in "python") and ("on" in "dragon"))

# I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print('jargon:', "jargon" in "I hope this course is not full of jargon")

# There is no 'on' in both dragon and python
print("There is no 'on' in both dragon and python: ", 'on' not in "dragon" or 'on' not in "python")

# Find the length of the text python and convert the value to float and convert it to string
length_python = len("Python")
print(type(length_python))
length_python = float(length_python)
print(type(length_python))
length_python = str(length_python)
print(type(length_python))

number = int(input("num: "))
print("the number is even:", number % 2 == 0)

# Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
print("the floor division of 7 by 3 == the int converted value of 2.7:", 7 // 3 == int(2.7))

# Check if type of '10' is equal to type of 10
print("Check if type of '10' is equal to type of 10:", type("10") == type(10))

# Check if int('9.8') is equal to 10
print("Check if int('9.8') is equal to 10:", int(9.8) == 10)

# Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hours = int(input("Enter Hours: "))
salary = int(input("Rate per hour: "))
print("Your weekly earning is:", hours*salary)

# Write a script that prompts the user to enter number of years. 
# Calculate the number of seconds a person can live. Assume a person can live hundred years
years = int(input("Enter number of years you have lived: "))
print("You have lived for", years * 365 * 24 * 60 * 60 )


# Write a Python script that displays the following table
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125
# print("1 1 1 1 1\n2 1 2 4 8\n3 1 3 9 27\n4 1 4 16 64\n5 1 5 25 125")
for i in range(1, 6):
    print(i, i**0, i, i*i, i**3)