while True:
    menu = """
press 1 for prime number
press 2 for fac number 
press 3 for reverse number 
press 4 for exit

""" 
print(menu)
choice = int(input("Enter choise :"))

if choice==1:
    print("prime number")
elif choice==2:
    print("Fac number")
elif choice==3:
    print("reverse number")
elif choice==4:
    print("Exit")
else
    print("invalid choise")