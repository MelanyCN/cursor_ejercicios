import random
from datetime import date, timedelta

import pandas as pd


def generar_ventas(n=250, start=date(2025, 1, 1), end=date(2025, 6, 30)):
    productos = [
        ("A", 10.0),
        ("B", 20.0),
        ("C", 7.5),
        ("D", 50.0),  
        ("E", 15.0),
        ("F", 5.0),  
        ("G", 30.0),
    ]

    dias = (end - start).days
    rows = []

    for _ in range(n):
        d = start + timedelta(days=random.randint(0, dias))
        prod, precio_base = random.choice(productos)

        if precio_base <= 7.5:
            cantidad = random.randint(5, 25)
        elif precio_base >= 50:
            cantidad = random.randint(1, 4)
        else:
            cantidad = random.randint(1, 10)

        precio = round(precio_base * random.uniform(0.95, 1.08), 2)

        rows.append({"fecha": d.isoformat(), "producto": prod, "cantidad": cantidad, "precio": precio})

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = generar_ventas()
    df.to_csv("ventas.csv", index=False)
    print("Generado ventas.csv con", len(df), "filas")
    print(df.head())
