secret=97
guess=0
while guess != secret:
    guess=int(input("a number between 1 and 100: "))
    if guess > secret :
        print("too high")
    
    elif guess < secret : 
        print ("too low")
else :
    print ("You are right! The answer is 97!")

