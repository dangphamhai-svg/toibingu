def snt(n):
    if (n<2):
        return False
    for i in range(2,int(n**0.5) + 1):
        if (n%i == 0):
            return False
    return True
while (True):
    n = int(input())
    if (n > 0):
        if (snt(n)):
            print("So Nguyen To")
        else:
            print("Hop so")
        break