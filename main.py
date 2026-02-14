import random
import time
n=random.randint(1,7)
def intro():
    print("May i ask your name?")
    global name
    name=input()
    print(name+" think of number between 1 and 7:")
    if n%2==0:
        x='even'
    else:
        x='odd'
    print("\nThis is a {} number".format(x))
    time.sleep(0.5)
    print("Go ahead!!!")

def pick():
    guess=int(input("enter number"))
    if guess>n:
        print("number too large")
    elif guess<n:
        print("number is too small")
    elif guess==n:
        print("correct number")
intro()

pick()
