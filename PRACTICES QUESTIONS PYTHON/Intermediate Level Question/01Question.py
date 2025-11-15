#Q -Write a Python function that prints the first n numbers of the Fibonacci series.

def fibonacci(n):
    a,b = 0,1
    series = []

    for _ in range(n):
        series.append(a)
        a, b = b,a+b

    return series

n=10
print("first",n,"Fibonacci Numbers:",fibonacci(n))

