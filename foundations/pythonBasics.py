print("Hello World!")

num = 12
print(num)

string = 'This is a string'
print(string)

string2 = 'This is also a string'
print(string2)

str1 = "hello"
str2 = 'hello'

print(str1 == str2) # True

char1 = 'a'
char2 = "a"

print(char1 == char2) # True

print(type(char1))
print(type(char2))
print(type(str1))
print(type(str2))


floatNum = 467456.787867656
print(floatNum)
print(type(floatNum))

name = 'Bharathi'
print(name)

name = 'Rajkumar'   # Reassigning the variable name to a new string value
print(name)

a = 3
b = 4
print("a / b: " + str(a / b))
print(a / b)

print("a // b: " + str(a // b))


a = 7
b = 3
print("a % b: " + str(a % b))

print("a < b: " + str(a < b))
print(a < b)

print("a > b: " + str(a > b))
print("a == b: " + str(a == b))
print("a != b: " + str(a != b))
print("a <= b: " + str(a <= b))
print("a >= b: " + str(a >= b))

a = 3
b = 7
c = 2
d = 7

print(a != c and b == d)
print(a == b or c != d)
print(not c)
print(not 0)

print(type(a == b))

a = True
b = False

print(a)
print(type(a))


#To take input from user
# num = input("Enter a number: ")
# print(num)
# print(type(num))    #The input function always returns a string, so the type of num will be <class 'str'>.

# str = input("Enter a string: ")
# print(str)
# print(type(str))

#conditional statements
def check_eligibility(age):
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")



# age = int(input("Enter your age: "))
# check_eligibility(age)



#Check a number is positive and even
def check_positive_even(num):
    if num > 0:
        if num % 2 == 0:
            print(f"{num} is positive and even")
        else:
            print(f"{num} is positive but not even")
    elif num < 0:
        if num % 2 == 0:
            print(f"{num} is negative and even")
        else:
            print(f"{num} is negative but not even")
    else:
        print(f"{num} is neither positive nor negative")


# num = int(input("Enter a number: "))
# check_positive_even(num)


def find_largest(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        print(f"{num1} is the largest number")
    elif num2 >= num1 and num2 >= num3: 
        print(f"{num2} is the largest number")
    else:
        print(f"{num3} is the largest number")


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))
# find_largest(a, b, c)



# for i in range(1, 11):
#     print(i)


# for i in range(0, 101, 2):
#     print(i)


for i in range(10, 0, -1):
    print(i)


def addTwoNumber(a, b):
    return a + b


print(addTwoNumber(3, 4))


arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(arr[0])
print(arr[1])

for i in range(len(arr)):
    print(arr[i])

arr.append(67)
arr.append(89)
arr.remove(3)

print(arr)

print(arr[1:11:2])

print(len(arr))
print(arr[-1:-15:-2])

fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry', 'orange', 'grape', 'kiwi', 'lemon', 'mango']

print(fruits[0][0:3])
print(fruits)

print(fruits[0:len(fruits)])
print(fruits[0:len(fruits):2])

for i in range(0, len(fruits)):
    print(fruits[i][0:1])


myString = "Hello, World!"
print(type(myString.split(" ")))

words = "This is a sample string for splitting."
listOfWords = words.split(" ")
print(listOfWords)

newString = myString.replace("Hello", "Hi")
print(newString)

print(myString.count("l"))

print(myString.lower())
print(myString.find("!"))

