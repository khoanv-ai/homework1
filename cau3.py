c = input()

if 'A' <= c <= 'Z':
    # Chuyển từ hoa sang thường
    print(chr(ord(c) + 32))
elif 'a' <= c <= 'z':
    # Chuyển từ thường sang hoa
    print(chr(ord(c) - 32))
else:
    print(c)