#print('hello world');
#print("hello worlds");
#print('''hello''');
#name = input('what is your name:')
#print(' HELLO GANESH HOW ARE YOU AT ME I AM FINE  ' + name)

#ask quation person name and favorite color thwn print message li 'ganesh like green'

'''name = input ("what is name:")
favorite_color =input("what is your favorite color:")
print(name + 'like ' + favorite_color)'''

#name = input("what is name:")
# type of connection

'''birth_year =input("birth_year:")
print(type(birth_year))
age =2019-int (birth_year)
print(type(age))
print(age)'''

'''birth_year = input("birth_year:")
print(type(birth_year))
age = 2021-int (birth_year)
print(type(age))
print(age)'''

'''help = input ('can you help me : ')
favorite_helper = ("ya show  my favorite helper kya tum meri helpa kar sakto ho ka:")
print(type(help))
print(help  + ' please help me come year help me  ' + favorite_helper)'''


#ask user thaei weight (in pounds)convert it to kilogram amd print on the terminal


'''weight_lbs =input('weight(lbs): ')
weight_kg = int (weight_lbs)*0.45
print(weight_kg)'''

#string python
#course="PYTHON IS BEGINNERS"
#lenght
#print(course[-0:-5])

#course ='''hi ganesh.
#here is our first email to you.
#thank you
#the support team'''
#print(course)

# '''weight =input('weight:')
# unit =input('(l)bs of (k)g :')
 #converted =weight*0.45
 #print(f"you are {converted} kilos")
 #else:
 #converted =weight *0.45
 #print(f"you are {converted} pounds")'''
    
  
  
  #formatted string#
  
#first ='sonal'
#last = 'ganyaa'
#message =first + '[' + last +'] is a coder'
#msg ='{first} [{last}] is a coder'
#
# 
# 
#
# print(message)

# while loop solution

'''i = 1
while i <= 5:
 print( '*' * i)
 i = i + 1
print("Done")'''

# guessing game solution

'''secret_number = 78
guess_count = 0
guess_limit = 3
while guess_count  < guess_limit:
 guess = int(input('Guess: ')) 
 guess_count += 1
 if guess == secret_number:
       print('You win!')
       break      
else:
      print("your procced ") 
if guess == secret_number:
      print("you are already win")'''
      
     
  # gaming car game solution'

'''command =""
started = False
while True:
command =input("> ").lower()
if command.lower() == "start":
if started:
print("car is  already started!")
else:
started = True
print("car started...")
elif command == "stop":    
if not started:
print(" car is already stopped!")   
else: 
started = False
print("car stopped.")
elif command == "help":
print("""
start - to start the car
 stop - to stop the car
quiit -to quit
 """ )
elif command == "quit":
break
else:
print("sorry, i don't understant that")


#for loop

#for item in 'python':
      #print(item)'''
      
'''for item in ['ganya', 'ganya', 'ganesh']:
      print(item)'''
'''for item in range(5,10, 2):
 print(item)'''
 
 
 #solution 
#for item in  range(3,50,3):
      #print(item)
   
  # solution
#prices = [10,20,30]  

#total = 0
#for price in prices:
     # total += price
#print(f"Total:{}")

# Nested loop

'''for x in range(4):
 for y in range(3):
       print(f'({x}), {y}')'''
       
       #solution
'''for x in range('x',5):
      for y in range('x',2):
           print(f'({x}),{y}')'''
           

'''number =[5,2,5,2,3]
for x_count in number:
      print('x' * x_count)'''
      
      #solution
      
'''number = [7,4,5,2]
for x_count in number:
      output = ''
      for count in range(x_count):
        output += 'x'
      print(output)'''


   # list
   
'''name = ['ganya','ganu', 'mosh','sarah','sonu']
print(name[2:4])'''

# solution

'''nummbers = [6, 3, 2, 10, 8, 4]
max = nummbers[0]
for number in nummbers:
      if number > max:
      max = number
print(max)'''


    # 2 damestion lists
#[
     # 1 2 3
     # 4 5 6
      #7 8 9
#]
'''matric = [
      [1, 2, 3],
      [4, 5, 6],
      [7, 8, 9]
]
for row in matric:
   for item in row:
         print(item) '''  
#matric[0][1] = 20
#
# print(matric[0][1])
  
 # list method
 
'''numbers = [5, 2, 1, 7, 4]
numbers.remove(1)
print(numbers)'''

'''numbers =[2, 3, 4,5, 6,7]
numbers.pop()
print(numbers)'''

'''numbers = [23, 43, 45, 45, 56]
numbers.insert(2,500)
print(numbers)'''
      
'''numbers = [2, 3, 4, 5, 6]
print(50 in numbers)'''

'''numbers = [5, 2, 1, 5, 7, 4]
print(numbers.count(5))   

numbers = [5, 2, 1, 5, 7,4]
print(numbers.sort())'''

'''numbers =[5, 2, 1, 6, 4, 7]
numbers.reverse()
print(numbers)'''








  #unpanking
#coordinates = (1, 2, 3)
#coordinates[0] * coordinates [1] * coordinates[2]
#x = coordinates[0]
#y = coordinates[1]
#z = coordinates[2]
#x, y, z = coordinates

#x, y, z = coordinates
#print(y)



  # dictionaries

'''curtomer ={
 "name": "vaishanvi ganyaa",
 "age": 30,
 " is_verified": True
      
}
curtomer["birthdate"] = "jan 1 1980"
print(curtomer["birthdate"])
#curtomer["name"] = "jack smith"
#print(curtomer["name"])  '''    


'''phone = input('phone: ')
digits_mapping ={
"1" -> "one"
"2" -> "two"
"3" -> "three"
"4" -> "four"
}
output = ""
ch in phone:
output +=digits_mapping.get(ch, "!") + " "
print(output)'''

# solution 

'''message = input (" > ")
world = message.split(' ')
emojis = {
      ":)": "🤣",
      ":(": "😂"
}
output = ""
for word in world:
      output += emojis.get(word, word) + " "
print(output)'''

 



phone =input(" > ")
contant = phone.Number(' ')
emojis = {
      ":)": "🧑‍💻",
      ":(": "😊"
      
}
ganyaa = ""
for phone in contant:
      output += emojis.get(phone, contant) + " "
      print(ganyaa)
 
#print('hello !..')

##def  greet_user():
 #     print('hi there!.')
  #    print('welcomes aboard')
      
#print("start")
#greet_user()
#print("finish")


'''def greet_user(first_name, last_name):
      print(f'hi {first_name} {last_name}')
      print('welcome aboard')
      
print("start")
greet_user("sonal", "ganyaa")
print("Finish")
'''

# function  return statement
'''def square(number):
      return number * number

#result = square(3)
#print(result)

print(square(3))     
         
'''
'''def square(number):
      print(number * number)
      return None
      
print(square(3))

try:
  age = int(input('age:'))
  print(age)
except valueError:
    print('onvalid value')'''
    
    
'''try:
      age =int(input('age:'))
      income = 20000
      risk = income /age
      print(age)
except ZeroDivisionError:
      print('age cannot be 0.')
except ValueError:
      print('invalid value')'''
      

 #   class object
 
'''class point:
         def move(self) :
               print("move")
               
               def move(self):
                     print("draw")
                     
point1 = point()
#point1.x =10#
point. y = 20
print(point1.x)

point1.draw()


 point2 = point()
 point2.x = 1
print(point2.x) '''



# constructors program
'''class point:
      def__init__(self, x, y):
            self. x = X
            self.y = y 
      def move(self):
            print("move")
            
      def draw(self):
     
     point = point(10,20)
     point.X = 11
     print(point.x)   '''
     
     
     # solution
     
'''class person:
           def talk(self):
                 print("talk")
sonal = person()
sonal.talk() '''


'''class people:
      def sonal(self):
            print("sonal") 
            
sonal = people()
sonal.sonal() '''
 
 # solution 
'''def find_max(number):
 max = number[0]
for number in number:
       if number > max:
            max = number
print(max)'''

'''from utils import find_max

number =[10, 3, 6, 2]
max = find_max(number)
print(max)'''



 
 #MODULE 
 
'''import random 
 
class dice:
      def roll(self):
            first = random.randit(1,6)
            second = random.randint(1,6)
            
sonal = dice()
print(dice.randint())'''


'''from pathlib import path
path = path("ecommerce")
print(path.exists())'''
  
 
'''from pathlib import path 
 
 path = path()
 for file in path.glob('*.py'):
 print(file)'''

 
 
                     
                
      

      
      



































































































































































































  
  
 

      
      


