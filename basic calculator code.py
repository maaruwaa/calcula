print("1 - Add")
print ("2 - Subtract")
print ("3 - Multiply")
print ("4 - Divide")
option = int(input("choose an option: "))

if(option in [1,2,3,4]):
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if(option == 1):
        print(num1 + num2)
    elif(option == 2):
        print(num1 - num2)
    elif(option == 3):
        print(num1 * num2)
    elif(option == 4):
        print(num1 / num2)
else:   
    print("Invalid operation entered")
print("the result of the operation enetered is {}".format(option))
