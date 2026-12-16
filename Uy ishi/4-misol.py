user = {
    "name": "Vali",
    "age": 19,
    "city": "Fergana"
}

kalit = input("Kalit nomini kiriting: ")

if kalit in user:
    print(user[kalit])
else:
    print("Bunday kalit topilmadi")
