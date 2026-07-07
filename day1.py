print ("hello")
def addnumber(a, b):
    return a + b
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
result = addnumber(a, b)
print("The sum of", a, "and", b, "is:", result)
for i in range(1, 10):
    if result + i > 10:
        break
    print("This is iteration number:", result + i)
