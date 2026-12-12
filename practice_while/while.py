n=int(input())#in range 2<n<1000
if 2<=n<=1000:
    print(n)
    while n!=1:
        if n%2==0:
            n=n//2
            print(n)
        else:
            n=(n*3)+1
            print(n)
else:
    print("invalid input")
