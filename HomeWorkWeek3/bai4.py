a,b = map(int,input().split())
if (a == 0 and b!=0):
    print("Phuong trinh vo nghiem")
elif (a==0) and b==0:
    print("Phuong trinh vo so nghiem")
else:
    print("x = ",-b/a)