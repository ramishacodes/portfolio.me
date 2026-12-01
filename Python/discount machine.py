bill = int(input("bill:"))
identity = str(input("student or public: "))


if bill >= 500 and identity == "student":
    char=50+5
if bill >= 500 and identity == "public":
    char=50
elif bill >= 400 and identity == "student":
    char=40+5
elif bill >= 400 and identity == "public":
    char=40
elif bill >= 300 and identity == "student":
    char=30+5
elif bill >= 300 and identity == "public":
    char=30
elif bill >= 200 and identity == "student":
    char=20+5
elif bill >= 200 and identity == "public":
    char=20
elif bill >= 100 and identity == "student":
    char=10+5
elif bill >= 100 and identity == "public":
    char=10
else:
    char=0

print(f"char paccho {char} taka, final bill hobe {bill - char}")