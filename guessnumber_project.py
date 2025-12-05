import random
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
x = (random.choice(numbers))
print(x)

attempts=0
def display():
    attempt = int(input("Make a guess:"))
    global x
    global attempts
    if attempt==x:
        print("Congratulations , Your guess is correct ")
        attempts=0
    else:
        attempts-=1
        print(f"You will be having {attempts} to guess the number ")
        if attempt<x:
            print("Your guess is too low ")
        else:
            print("Your guess is too high ")    
        while attempts > 0:
            display()

def easy(): 
    global attempts
    attempts+=10
    print(f"You will be having {attempts} to guess the number ") 
    display()        
                                    
def hard(): 
    global attempts               
    attempts+=5
    print(f"You will be having {attempts} to guess the number")  
    display()
   
print("Choose any number between 1 to 50 ")
choose = str(input("Choose level of difficulty...Type 'easy' or 'hard' :")).lower()
if choose=='easy':
    easy()    
elif choose=='hard':
    hard()
else:
    print("You have entered wrong level")        
  
         
                
        


