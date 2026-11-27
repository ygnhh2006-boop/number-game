import random 
code = random.randint(1,1000)
#start= input("start to guess for me if yeady type 1 ") if u wanna do sth ike this u should do :
start = ""
while start != "1":
    start= input(" ready? type 1 to go")
n = 0
while n != code:
    n=int(input("guess a numberrrr "))
    if n < code:
        print("yuks! go higher")
    elif n > code:
        print("ahhh no, go lower this time")
    else:
        print("FUCK YEAAAAAA")

