def Cal(s):
    a,operator,b = s.split(' ')
    a = int(a)
    b = int(b)
    if (operator == '+'):
        return a+b
    elif operator == '-':
        return a-b
    elif operator == '*':
        return a*b
    else:
        rs = a/b
        return f"{rs:.2f}"
s = input()
print(Cal(s))