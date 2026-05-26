a = int(input("enter the value of a :- "))
b = int(input("enter the value of b :- "))
opp = input("enter the opp :- +,-,*,/")
if opp == '+' :
    print(a+b)
elif opp == '-' :
    print(a-b)  
elif opp == '*' :
    print(a*b)
elif opp == '/' :
    print(a/b)
else:
    print("invalid opp")    
        