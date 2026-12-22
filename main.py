import random
''' stone paper scissor
stone=1
paper=-1
scissor=0'''

computer=random.choice([-1,1,0])
youstr=input("enter your choice btw stone,paper,scissor:")
youdict={"stone":1,"paper":-1,"scissor":0}
you=youdict[youstr]
reversedict={1:"stone",-1:"paper",0:"scissor"}

print(f"computer choice is {reversedict[computer]} and your choice is {reversedict[you]}")

if(computer==you):
    print("draw")
else:
    if(computer==-1 and you==0):
        print("you won")
    elif(computer==-1 and you==1):
        print("you lose")
    elif(computer==1 and you==-1):
            print("you won")
    elif(computer==1 and you==0):
            print("you lose")
    elif(computer==0 and you==1):
            print("you won")
    elif(computer==0 and you==-1):
            print("you lose")
    else:
          print("something went wrong")