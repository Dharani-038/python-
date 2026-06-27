#arithmetic operator
a=20
print(a)
b=10
print(b)
print("addition",a+b)
print("subtraction",a-b)
print("multiplication",a*b)
print("division",a/b)
print("floor division",a//b)
print("remainder",a%b)


#assignment operator
x=6
print(x)
x+=5
print(x)
x-=2
print(x)
x*=4
print(x)
x//=4
print(x)

#comparision operators
abi=31
jai=55
print(abi==jai)
print(abi!=jai)
print(abi>jai)
print(abi<jai)

person1age=20
person2age=22
print(person1age>=person2age)
print(person1age<=person2age)

#logical operators
temperature=30
if temperature>0 and temperature<20:
    print("humid day")
else:
    print("the temperature is bad")
temperature=-10
if temperature>0 and temperature<30:
    print("humid day")
else:
    print("the temperature is bad")
sunny = False
if not sunny:
    print("its cloudy outside")
else:
    print("its sunny outsie")

#special operators
a=["kiwi","blueberry","strawberry"]
b=["kiwi","blueberry","strawberry"]
print(a is b)
print(a is not b)
a=b
print(a is b)

#membership operators
x=["mango","watermelon","pineapple"]
if "watermeon" not in x:
    print("present")
else:
    print("absent")
    print("mango"in x)
    print("pineapple"in x)

#bitwise operators
a=10
b=12
print(a&b)
print(a|b)
print(a^b)
print(~a)
print(~b)
print(a<<2)
print(b>>2)

