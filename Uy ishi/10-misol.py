students = {
    "Ali": 75,
    "Vali": 90,
    "Sami": 45,
    "Hasan": 85,
    "Olim": 55,
    "Karim": 95
}

print("O'quvchilar soni:", len(students))

jami_ball = sum(students.values())
ortacha_ball = jami_ball / len(students)

print("Umumiy ball:", jami_ball)
print("O'rtacha ball:", ortacha_ball)

yuqori_ball_olganlar = {}
for ism, ball in students.items():
    if ball > 60:
        yuqori_ball_olganlar[ism] = ball

print("60 dan yuqori ball olganlar:", yuqori_ball_olganlar)

eng_yuqori_ism = max(students, key=students.get)
print("Eng yuqori ball olgan o'quvchi:", eng_yuqori_ism)
print("Uning bali:", students[eng_yuqori_ism])
