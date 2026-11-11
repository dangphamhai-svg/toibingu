x = int(input())
gio = x//3600
x = x - 3600*gio
phut = x//60
x = x - 60*phut
print(gio,phut,x)