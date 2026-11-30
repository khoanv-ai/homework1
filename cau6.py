du_lieu = input().split()
while len(du_lieu) < 3:
    du_lieu.extend(input().split())

a, b, c = float(du_lieu[0]), float(du_lieu[1]), float(du_lieu[2])

if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
    p = (a + b + c) / 2
    s = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    print(f"{s:.1f}")
else:
    print("Khong phai 3 canh cua tam giac")