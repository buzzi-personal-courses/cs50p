score = int(input("grade: "))

if 90 <= score <= 100:
    print("grade: A")
elif 80 <= score < 90:
    print("grade: B")
elif 70 <= score < 80:
    print("grade: C")
elif 60 <= score < 70:
    print("grade: D")
else:
    print("grade: F")


if score >= 90:
    print("grade: A")
if score >= 80:
    print("grade: B")
if score >= 70:
    print("grade: C")
if score >= 60:
    print("grade: D")
