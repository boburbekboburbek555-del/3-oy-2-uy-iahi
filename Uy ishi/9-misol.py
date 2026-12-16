products = {
    "phone": 500,
    "laptop": 1200,
    "tablet": 300,
    "watch": 150,
    "keyboard": 100
}

eng_arzon_nom = min(products, key=products.get)

print(f"Eng arzon mahsulot: {eng_arzon_nom}")
print(f"Narxi: {products[eng_arzon_nom]}")
