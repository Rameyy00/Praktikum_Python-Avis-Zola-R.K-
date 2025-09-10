# Koding Casting data types
str_number="234"
str_number_to_int=int(str_number)
print("before casting : ", str_number,", the data type is", type(str_number))
print("after casting : ", str_number_to_int,", the data type is",type(str_number_to_int))


interger = 12345
interger_to_str = str(interger)
print("before casting : ",interger,", the data type is",type(interger))
print("after casting : ",interger_to_str,", the data type is",type(interger_to_str))

num_int = 1
num_bool = bool(num_int)
print(num_bool, type(num_bool))
num_int = 0

num_bool = bool(num_int)
print(num_bool, type(num_bool))


# Koding comparison operators
8 == 8

8 != 9

8 > 9

8 < 9

8 <= 9

9 >= 9


# Koding logical operators
a = True
b = True
print(a and b)
print(a or b)
print(not b)
5 > 6 and 6 < 7

#Koding arithmetic operators
e = 8
f = 2

sum = e + f
print(f"The sum of e with f is : {sum}\n")
red = e - f
print(f"The reduction of e with f is : {red}\n")
multi = e * f
print(f"The multipication of e with f is : {multi}\n")
divi = e / f
print(f"The quotient of e with f is : {divi}\n")
mod = e % f
print(f"The remainder of e with f is : {mod}\n")
pow = e ** f
print(f"The power of e of f is : {pow}\n")

#Koding Input Output

name = str(input("What is your name : "))
age = int(input("What's your age : "))
print("Name: ", name)
print("Age: ", age)


print('Hi all! I am', name, 'age', age, 'years old')


print(f'Hi all! I am {name} age {age} years old')


print(f'Hi all! I am %s age %d years old'%(name, age))

print(30*"=")
print("Temperature Calculator Program")
print(30*"=")

#Koding Conditionals Dan Exception Handling
#Using If-Else
try:
    your_GPA = float(input("Enter your GPA: "))
    if 4.0 >= your_GPA >= 0.0:
        if 4.0 >= your_GPA >= 3.80:
            print(f"Damn you've got a magna cumlaude with your {your_GPA} GPA")
        elif 3.50 <= your_GPA < 3.80:
            print(f"Cool!! You've got a cumlaude with your {your_GPA} GPA")
        elif 3.00 <= your_GPA < 3.50:
            print("You've got a stable GPA tho")
        else:  
            print("You need a stable GPA")
    else:
        print(f"Sorry, your GPA {your_GPA} is out of range and invalid")
except:
    print("Please enter a valid GPA")

    #Using match case
try:
    status_code = int(input("Enter your status code: "))
    print("Your code means:")
    
    match status_code:
        case 200:
            print("Success!")
        case 400:
            print("Bad Request")
        case 401:
            print("Unauthorized")
        case 402:
            print("Payment Required")
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case 500:
            print("Internal Server Error")
        case _:
            print("Unknown status code")
except ValueError:
    print("Please enter a valid status code (as a number)")


#Ternary
a = 3
b = "Even Numbers" if a % 2 == 0 else "Odd Numbers"
print(b)

#Using Loops
for i in range(5):


# For loop with range
    print("Data science is easy!")

# Print a separator line
print("=" * 50)

# For loop with step of 2 (prints for i = 1 and i = 3)
for i in range(1, 5, 2):
    print("Data science is easy!")

   #Keyword control
    if i == 2:
        continue  
    if i == 4:
        break  
    print(i)

    