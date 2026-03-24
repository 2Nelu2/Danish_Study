##############################################################
#### My challenge to build anything with what i know atm #####
##############################################################


#decorative functions 

def sl():            
 e = "_"
 print(e * 40)

def fl():
 i = "*•"
 print(i * 20)

def spl():            
 e = "_"
 print(e * 40)
 print(e * 40)
 print(e * 40)
 print(e * 40)    #there is probably a way to repeat this have to check
 
#intro
 
sl()
fl()
print("••WILL YOU SURVIVE APOCALYPSE???••")
fl()
sl()
	
print("answer these questions to find out now <3")
print("(this method was developed by danish scientists)")

spl()
	
	
#a list serves as point counter

result_calc = []

fl()
print("QUESTION 1")
print("what is most important to you? ")

print("-Family")
print("-Food")
print("-Fucking")
question_1 = input("type 1,2 or 3 to answer: ")


#functions to give out points into the list
     

def one_point():
 print("--choice logged in--")
 result_calc.append(1)
 spl()

def two_points():
 print("--choice logged in--")
 result_calc.append(1)
 result_calc.append(1)
 spl()

def three_points():
 print("--choice logged in--")
 result_calc.append(1)
 result_calc.append(1)
 result_calc.append(1)
 spl()

#answer to question 1

if question_1 == "1":
	two_points()
elif question_1 == "2":
	three_points() 
else:
	one_point()

  
fl()
print("QUESTION 2")
print("where did your mother birth u? ")   
print("-first world country")
print("-second world country")
print("-third world country") 

question_2 = input("type 1,2 or 3 to answer: ")

if question_2 == "1":
	three_points()
elif question_2 == "2":
	two_points() 
else:
	one_point()

fl()
print("QUESTION 3")
print("are you afab, amab or u prefer not to answer? ")   
print("-afab")
print("-amab")
print("-prefer not to answer") 

question_3 = input("type 1,2 or 3 to answer: ")

if question_3 == "1":
	one_point()
elif question_3 == "2":
	three_points() 
else:
	two_points()
	
fl()
print("QUESTION 4")
print("would u eat human flesh?: ")   
print("-Yes")
print("-NO")
print("-depends on wether it smells good and has salt") 

question_4 = input("type 1,2 or 3 to answer: ")

if question_4 == "1":
	two_points()
elif question_3 == "3":
	three_points() 
else:
	one_point()
spl()
fl()	

points = len(result_calc)    #counts amounts of items in the list

if points <= 3:
	print("YOUR RESULT: sadly you wont survive :(")
elif points <= 6:
	print("YOUR RESULT: your chances of survival are mid..")
    
else:
	print("YOUR RESULT: you`ll probably make it, pls take me with u!")

fl()
spl()
spl()

print("Thank you for partaking and Good Luck <3") 	


#print(result_calc)  this was to check if my list works




