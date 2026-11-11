import math
ix,iy,r = map(int,input().split())
x,y = map(int,input().split())
dist = math.sqrt((x-ix)**2 + (y-iy)**2)
if (dist <= r):
    print("Trong")
else:
    print("Ngoai")