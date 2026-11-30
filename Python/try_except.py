try:
    num=int(input("Enter a number"))
    result=100/num
    print("result :",result)
except ZeroDivisionError:
    print("Number cannot be divided by zero")
except ValueError:
    print("Please enter digit")
