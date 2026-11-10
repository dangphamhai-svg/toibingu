s = input()
if s == 'A':
    print("Đây là trường hợp đặc biệt")
else:
    print(chr(ord(s) + 32 - 1))