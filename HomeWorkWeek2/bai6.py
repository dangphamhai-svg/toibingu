def isTriangle(a, b, c):
    if (a+b>c) and (a+c>b) and (b+c>a):
        return True
    else:
        return False
    
a, b, c = map(int,input().split())
if (isTriangle(a,b,c) == False):
    print("Khong phai la ba canh cua tam giac")
if (a*a+b*b==c*c):
    print(f"{a*b/2:.1f}")
if (a*a+c*c==b*b):
    print(f"{a*c/2:.1f}")       
if (b*b+c*c==a*a):
    print(f"{c*b/2:.1f}")
