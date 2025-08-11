def is_prime(m):
    is_prime = True
    if m <=1:
        is_prime=False
    else:
        for i in range(2,int(m**0.5)+1):
            if m%i==0:
                is_prime = False
                break
        if is_prime:
            print(m,"is a prime")
m= int(input())
n=int (input())
if m>n or (m <0 and (n< 1)):
   print("enter valid range")
elif (m<0 and n<=1):
   print("enter a valid range")
else:
    for i in range(m,n+1):
        is_prime(i)