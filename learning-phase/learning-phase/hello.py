#source : https://www.youtube.com/watch?v=ygXn5nV5qFc
#press alt+z to wrap the text in vscode.


# #AI is big right now and maybe its bigger in the future. And its a great help!

print("Hello, World! Welcome to the learning phase.")

first_name = "Columbina"
last_name = "Hyposlenia"

is_alive = True

full_name = first_name + " " + last_name #String manipulation

print(f"Moon goddess name is {first_name} {last_name}.")

long_dash = "_" * 300
print(long_dash)
print(f"The length of long dash is : {len(long_dash)} dashes")

# you can format the string directly in the variable assignment as well.
trilune_moon_goddess = f"{full_name} is the trilune moon goddess of tevyat"

trilune_moon_goddess.title() # this will capitalize the first letter of each word in the string.

# now lets talk about input in python 

input_name = input("what is your fav char name in genshin impact: ") # this will take the input from the user and save it in the variable input_name.

print("your fav char from genshin impact is " + input_name)




#This is how you comment in python.

"""
ohh yeah try using shift+enter if you are still using 
jupyter notebook to run the code. 
its a great helper to run the code in chunks and see the output immediately.
"""

my_long_string = """
this is a long string. and it is called docstring(literal string). 
It is used to write long strings in multiple lines.
it is also used to write documentation for functions, classes, and modules in python.
"""
print(my_long_string)

#the multi-line comment some says it and literal string some says it. but it is used for both purposes.


#Boolean values are used to represent the truth value of an expression. It can be either True or False.

is_alive = True
print(f"Is {full_name} alive?: {is_alive}")

name = "Alice"
age = 25
has_liscense = True
drunk = False

can_drive = age >= 18 and has_liscense and not drunk
print(f"Can {name} drive?: {can_drive}")

#umm here is some more boolean expressions for your brain to adapt you idiot.
#known as truth tables in logic.
print("Truth Table")
# AND: Both must be True
print(True and True)    # True
print(True and False)   # False
print(False and False)  # False

# OR: At least one must be True  
print(True or False)    # True
print(False or False)   # False

# NOT: Flips the value
print(not True)         # False
print(not False)        # True

#if else ladder
temperature = 30

if temperature > 30:
    print("It's a hot day.")
elif temperature > 20:
    print("It's a nice day.")
elif temperature > 10:
    print("It's a bit cold.")
else:
    print("It's cold.")

#the indentation are important in if else statements.
#no need to show the nested if else statements ig.

# lets explore the range function a bit more.
for i in range(5):
    print(i)

for i in range(2, 10):# will stop at 9(10 is exclusive)
    print(i)

for i in range(0, 10, 2):# will stop at 8(10 is exclusive)
    print(i) #why: third is the increment value. just like ++ means add 1 to i. this means add 2 to i. so it will print 0, 2, 4, 6, 8.


#loops bitch
for i in range(5):
    print(f"Iteration {i}")

#explaination:
"""
for = telling that this is a 'for' loop

i = iteratiion you can use anything here (s , asd, etc) but i is commonly used as a variable name for iteration.

in = this is used to specify the range or collection to iterate over.

range(5) = this is a built-in function that generates a sequence of numbers from 0 to 4 (5 is exclusive).

then ':' is used to indicate the start of the block of code that will be executed for each iteration of the loop.

and then comes your code when you are done writing that block of code you can just unindent and the loop will end.

or if you wanna write a nested loop you can just indent again and write your code for the nested loop.
"""

#time for lists
my_list = ["the list is so cool", 42, True, 3.14, age,full_name]
#python is flexible and beutiful like that. you can store different types of data in a list.

#lets use loops to print the list
for item in my_list:
    print(item)

# we can take the data inside the list and save it in a variable as well.
list_feedback = my_list[0] # this will save the first item of the list in the variable list_feedback.
print(list_feedback)

#we can also use negative indexing to access the items from the end of the list.
moon_goddess_name = my_list[-1] # this will save the last item of the list in the variable moon_goddess_name.
print(moon_goddess_name)

#and we can also use slicing to access a range of items in the list.
first_three_items = my_list[0:3] # this will save the first three items of the list in the variable first_three_items.
print(first_three_items)

#quick functions

my_list.insert(1, "inserted item") # this will insert a new item at the specified index (1 in this case).

my_list.remove(42) # this will remove the specified item from the list.

my_list.pop() # this will remove the last item from the list and return it.

my_list.append("new item") # this will add a new item to the end of the list.

print(my_list)
my_numbers = [1, 2, 3, 4, 5]
my_numbers.sort() # this will sort the list in ascending order.
print(my_numbers)
my_numbers.reverse() # this will reverse the order of the list.
print(my_numbers)


#Now lets talk bout dictionaries. they are like lists but they store data in key-value pairs.

person = {
    "name": "rerir", 
    "age":500,
    "nation": "Khaenri'ah"
}

print(person["name"]) # this will print the value of the key "name" in the dictionary person.

del person["age"] # this will delete the key-value pair with the key "age" from the dictionary person.

person["wife_name"] = "tholindis" # this will add a new key-value pair to the dictionary person.
print(person["wife_name"]) # this will print the value of the key "wife_name" in the dictionary person.

print(person)

person.keys()# this will return a list of keys in the dictionary.
person.values()# this will return a list of values in the dictionary respectively.
person.items() # this will return a list of tuples containing the key-value pairs in the dictionary

#time for tuples. They are like lists but they are immutable.
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple[0]) # this will print the first item of the tuple.

correct_tuple = (1,)#this will be counted as a tuple.
incorrect_tuple = (1) # this is not a tuple, it is just an integer.

#time for sets. They are like lists but they are unordered and do not allow duplicate items.
my_set = {1, 2, 3, 4, 5}
print(my_set) # this will print the set. the order of the items may not be the same as you defined it.

#time for functions
def greet(name):
    print(f"hello {name}!!")
greet("macky")
greet(full_name) # you can also pass variables as arguments to the function.

def function_with_parameters(param1,param2="permanent_value"):
    print(f"this is a function with parameters: {param1} and {param2}")
function_with_parameters("PARAMETER1", "PARAMETER2")
function_with_parameters(param2="PARAMETER2", param1="PARAMETER1") # you can also specify the parameters in any order when calling the function.

function_with_parameters(param1="parameter 1") # if you do not specify a value for a parameter that has a default value, it will use the default value.


def function_works_like_a_charm():
    return "this function works like a charm!!"

result = function_works_like_a_charm() # this will save the return value of the function in the variable result.

print(result) # this will print the value of the variable result.

#return is the statement that gives back the value of the think you said to the function"like I give function a apple to cut and say when you are done cutting the apple give me back number '0' to tell me that there were no problems with cutting apple

#well lets make a lil function and why not

def check_weather(temperature):
    if temperature >50:
        return "holy shit it's damn hot!"
    elif temperature >30:
        return "it's a hot day."
    elif temperature >20:
        return "it's a nice day."
    elif temperature >10:
        return "it's a bit cold."
    elif temperature >-10:
        return "damn its cold!"
    else:
        return "ice age is coming."
    
check_weather(21)#well well this was ez to cook


def calculate_total(price,tax_rate=0.8,discount=10):
     

    # calculation here
    tax = price * tax_rate
    final_price = price + tax - discount
5
    # printing the answer here
    print(f"Total price: ${final_price:.2f}")

calculate_total(price=100)

#please make yourself get to know the public and local variables.
#thats something important, no?

#now i will show you the difference of using return statement and not using it

def add_print(a,b):
    print(a+b)#this will print it but not return it why because the print statement job is to print not to return anything.so if you want it to return or want to store the result in a value in an variable you better cry to return statement then. (huh i am tired bye)

add_print_result = add_print(5,10)
print(add_print_result) # this will print none, why?because the you call the function add_print to do the stuff but you never told it to give you anything in return.

def add_return(a,b):
    return a + b # this will return the sum

add_return_result = add_return(5,10)
print(add_return_result)#printing the result returned by the function through return statement.






