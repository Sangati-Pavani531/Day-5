def fibb(n):
    if n <=0 :
        return 0
    if n == 1:
        return fibb(n-1)
n=int(input("Enter a number: "))
print(fibb(n))