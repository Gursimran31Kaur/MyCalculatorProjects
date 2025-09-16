operator  = input(" Enter a operator ( + - * /):  ")
valid_operator = ( "+","-","*","/")
x1 = int(input("Enter the first number: "))
x2 = int(input("Enter the second number: "))
if operator in valid_operator:
    if operator == "+":
        print( x1 + x2 )
    elif operator == "-":
        print( x1 - x2 )
    elif operator == "*":
        print( x1 * x2 )
    else:
        if x2!=0:
         print( x1 / x2 )
        else:
         print ("It is undefined")
else:
    print( "Operator is not valid")
    exit
    
    
