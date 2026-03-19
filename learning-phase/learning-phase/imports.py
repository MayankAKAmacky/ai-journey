#the module is a file of python code that can be imported into other python files. It allows you to reuse code and organize your project better. You can import a module using the import statement followed by the name of the module. For example, if you have a module named "math_utils.py" that contains some mathematical functions, you can import it in another file like this:

#1.importing the whole module
import math 
# now lets use the sqrt function from the math module
root = math.sqrt(16) # this will calculate the square root of 16 and save it in the variable 'root'.
print(root)

# second method to import the specfic function from the module
from math import sqrt , pi # this will import only the sqrt and pi functions from the math module.

square_root = sqrt(25) # this will calculate the square root of 25 and save it in the variable 'square_root'.
print(square_root)

#note you dont need to import something two times i just did to show you.

#and always use the import statement at the top of the file until you a reason to import it somewhere else in the file.

import random 

random_number = random.randint(1,10) # this will generate a random integer between 1 and 10 and save it in the variable 'random_number'.
print(random_number)

# you can also you use this one

random_fruits = random.choice(["apple","banana","orange"]) # this will randomly select a fruit from the list and save it in the variable 'random_fruits'.
print(random_fruits)

import datetime

current_date = datetime.date.today() # this will get the current date and save it in the variable 'current_date'.
print(current_date)

#we can also give an alias to the imported module 

import math as M #this will import the math module and give it the alias 'M'. Now you can use 'M' instead of 'math' to access the functions in the math module.

square_root = M.sqrt(36) # this will calculate the square root of 36 using the alias 'M' and save it in the variable 'square_root'.
print(square_root)



