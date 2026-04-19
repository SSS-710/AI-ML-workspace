# function - block of site that perform a specific task = reusable components of code

# def hello():
#     print("hello")
# hello()

# def sum(a,b):
#     s = a+b
#     return s
# ans = sum(3,8)
# print (ans)

# def calc(a,b,c):
#     sum = a+b+c
#     return sum/3
# print(calc(2,4,6))

# TYPES OF FUNCTIONS =  built-in  ,  User defined

#  LAMBDA FUNCTION = lambda a,b,c: a+b+C/expression

# avg = lambda a,b: (a+b)/2
# print(avg(2,4))

def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact
n = int(input("enter n:"))
print(factorial(n))
