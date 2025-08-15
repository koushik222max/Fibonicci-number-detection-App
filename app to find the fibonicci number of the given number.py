def fib(n):
    if n==0: 
        return 0
    elif n==1:
        return 1

    else:
        return fib(n-1)+fib(n-2)                 #RECURSSIVE FUNCTION

a=int(input('Enter the number to find it\'s fibbinoccinumber:'))
result=fib(a)

print(f'The fibonicci number of {a} is:',result)

