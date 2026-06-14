# Exercises: Level 1

# Inside 30DaysOfPython create a folder called day_2. Inside this folder create a file named variables.py

# Write a python comment saying 'Day 2: 30 Days of python programming'

# Declare a first name variable and assign a value to it
first_name = "Rafif Azzam"
# Declare a last name variable and assign a value to it
last_name = "Hernawan"
# Declare a full name variable and assign a value to it
full_name = "Rafif Azzam Hernawan"
# Declare a country variable and assign a value to it
country = "Indonesia"
# Declare a city variable and assign a value to it
city = "Depok"
# Declare an age variable and assign a value to it
age = 17
# Declare a year variable and assign a value to it
year = 2026
# Declare a variable is_married and assign a value to it
is_married = False
# Declare a variable is_true and assign a value to it
is_true = True
# Declare a variable is_light_on and assign a value to it
is_light_on = True
# Declare multiple variable on one line
a, b, c = "Rafif", "Azzam", "Hernawan"

#==============================================
# Exercises: Level 2

# Check the data type of all your variables using type() built-in function
kumpulan_variabel = [first_name, last_name, full_name, country, city, age, year, is_married, is_true, is_light_on, a, b, c]
for var in kumpulan_variabel:
    print(type(var))

print("--------------------------")

# Using the len() built-in function, find the length of your first name
print(len(first_name))

# Compare the length of your first name and your last name
print(len(last_name))

# Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4
print(f"{num_one}, {num_two}")

# Add num_one and num_two and assign the value to a variable total
num_total = num_one + num_two
print(num_total)

# Subtract num_two from num_one and assign the value to a variable diff
num_diff = num_two - num_one
print(num_diff)

# Multiply num_two and num_one and assign the value to a variable product
num_product = num_one * num_two
print(num_product)

# Divide num_one by num_two and assign the value to a variable division
num_div = num_one / num_two
print(num_diff)

# Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
num_remain = num_two % num_one
print(num_remain)

# Calculate num_one to the power of num_two and assign the value to a variable exp
num_exp = num_one ** num_two
print(num_exp)

# Find floor division of num_one by num_two and assign the value to a variable floor_division
num_floor_div = num_one // num_two
print(num_floor_div)

#========================================
# The radius of a circle is 30 meters.
# Calculate the area of a circle and assign the value to a variable name of area_of_circle
area_of_circle = 3.14 * 30 * 30
print(int(area_of_circle))
# Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
circum_of_circle = 2 * 3.14 * 30
print(circum_of_circle)
# Take radius as user input and calculate the area.
radius = int(input("Radius of your circle: "))
area_of_circle_user = radius*radius*3.14
print(area_of_circle_user)
# Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
first_name_user = str(input("First name: "))
last_name_user = str(input("Last name: "))
country_user = str(input("Country: "))
age_user = int(input("Age: "))
# Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords
# 🎉 CONGRATULATIONS ! 🎉

