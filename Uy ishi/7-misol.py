students = {
    "Ali": 70,
    "Vali": 85,
    "Sami": 60,
    "Hasan": 95
}

yuqori_ball = {}

for ism, ball in students.items():
    if ball > 80:
        yuqori_ball[ism] = ball

print(yuqori_ball)
