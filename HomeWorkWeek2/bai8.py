
ten = input("Ten chu ho: ")
cu = int(input("Chi so thang truoc: "))
moi = int(input("Chi so thang nay: "))

dien = moi - cu

if dien <= 50:
    tien = dien * 1984

elif dien <= 100:
    tien = 50 * 1984 + (dien - 50) * 2050

elif dien <= 200:
    tien = 50 * 1984 + 50 * 2050 + (dien - 100) * 2380

elif dien <= 300:
    tien = 50 * 1984 + 50 * 2050 + 100 * 2380 + (dien - 200) * 2998

elif dien <= 400:
    tien = 50 * 1984 + 50 * 2050 + 100 * 2380 + 100 * 2998 + (dien - 300) * 3350

else:
    tien = 50 * 1984 + 50 * 2050 + 100 * 2380 + 100 * 2998 + 100 * 3350 + (dien - 400) * 3460

tien = int(tien * 1.08)

print("Ho va ten:", ten)
print("Tien phai tra la:", tien)
