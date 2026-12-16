sales = {
    "Monday": 150000,
    "Tuesday": 200000,
    "Wednesday": 180000,
    "Thursday": 250000,
    "Friday": 300000
}

jami = 0

for kun, summa in sales.items():
    print(f"{kun}: {summa}")
    jami += summa

print("Umumiy savdo:", jami)
