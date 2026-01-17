import math

def calc_area():
        print("a. Circle")
        print("b. Square")
        print("c. Rectangle")
        print("d. Triangle")
        print("e. Parallelogram")
        print("f. Trapezoid")
        option = input("Select shape to find area: ")
        if option=='a':
            r = int(input("Enter radius: "))
            cir_area = 3.14 * r * r
            print(f"Area of Circle is {cir_area}")
        elif option=='b':
            side = int(input("Enter side: "))
            squ_area = side * side
            print(f"Area of Square is {squ_area}")
        elif option=='c':
            width = int(input("Enter width: "))
            height = int(input("Enter height: "))
            rec_area = width*height
            print(f"Area of Rectangle is {rec_area}")
        elif option=='d':
            base = int(input("Enter base: "))
            h = int(input("Enter height: "))
            tri_area = 0.5*base*h
            print(f"Area of Triangle is {tri_area}")
        elif option=='e':
            b = int(input("Enter base: "))
            he = int(input("Enter height: "))
            par_area = b * he
            print(f"Area of Parallelogram is {par_area}")
        elif option=='f':
            base1 = int(input("Enter base1: "))
            base2 = int(input("Enter base2: "))
            hei = int(input("Enter height: "))
            tra_area = 0.5(base1+base2)/hei
            print(f"Area of Trapezoid is {tra_area}")

print("1* Addition *")
print("2* Subtraction *")
print("3* Multiplication *")
print("4* Division *")
print("5* Exponentiation *")
print("6* Binary Addition *")
print("7* Binary Subtraction *")
print("8* Square Root *")
print("9* Logarithmic *")
print("10* Area *")

operation = int(input("Which operation do you want to perform? "))
res = 0
if(operation in [1,2,3,4,5,6,7,8,9,10]):
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    
    if(operation==1):
        res = num1 + num2
    elif operation==2:
        res = num1 - num2
    elif operation==3:
        res = num1 * num2
    elif operation==4:
        res = num1/num2
    elif operation==5:
        res = num1**num2
    elif operation==6:
        res = bin((num1+num2))
    elif operation==7:
        res = bin((num1-num2))
    elif operation==8:
        res1 = num1**0.5
        res2 = num2**0.5
        res = res1+res2
    elif operation==9:
        base = int(input("Enter base: "))
        res = math.log(num1,base)
        res = math.log(num2,base)
    elif operation==10:
        calc_area()
    else:
        print("Invalid operation entered:(")
        
print("Result of operation is ",format(res))











