from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


DATA = Path("ventas.csv")
OUTDIR = Path("output")


def main():
    OUTDIR.mkdir(exist_ok=True)

    # 1) Cargar datos
    df = pd.read_csv(DATA, parse_dates=["fecha"])

    # asegurar tipos
    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce").fillna(0).astype(int)
    df["precio"] = pd.to_numeric(df["precio"], errors="coerce").fillna(0.0)

    # 2) Calcular ventas totales por mes (ingresos)
    df["ingreso"] = df["cantidad"] * df["precio"]
    df["mes"] = df["fecha"].dt.to_period("M")

    ventas_por_mes = df.groupby("mes")["ingreso"].sum().sort_index()
    print("\n=== Ventas por mes (ingresos) ===")
    print(ventas_por_mes)

    # 3) Producto más vendido y con mayores ingresos
    ventas_prod = df.groupby("producto").agg(
        cantidad=("cantidad", "sum"),
        ingreso=("ingreso", "sum"),
    ).sort_values("ingreso", ascending=False)

    mas_vendido = ventas_prod["cantidad"].idxmax()
    mayor_ingreso = ventas_prod["ingreso"].idxmax()

    print("\n=== Resumen por producto ===")
    print(ventas_prod)

    print(f"\nProducto más vendido (unidades): {mas_vendido} ({ventas_prod.loc[mas_vendido, 'cantidad']})")
    print(f"Producto con mayores ingresos: {mayor_ingreso} ({ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f})")

    # 4) Gráfico ventas por mes
    vpm = ventas_por_mes.copy()
    vpm.index = vpm.index.astype(str)

    plt.figure(figsize=(8, 4))
    vpm.plot(kind="bar")
    plt.title("Ventas por Mes (Ingresos)")
    plt.xlabel("Mes")
    plt.ylabel("Ingresos")
    plt.tight_layout()
    plt.savefig(OUTDIR / "ventas_por_mes.png")
    plt.show()

    # 5) Gráfico top 5 productos por ingresos
    top5 = ventas_prod.nlargest(5, "ingreso")

    plt.figure(figsize=(8, 4))
    plt.bar(top5.index, top5["ingreso"])
    plt.title("Top 5 Productos por Ingresos")
    plt.xlabel("Producto")
    plt.ylabel("Ingresos")
    plt.tight_layout()
    plt.savefig(OUTDIR / "top5_productos.png")
    plt.show()

    print("\nGráficos guardados en:", OUTDIR.resolve())


if __name__ == "__main__":
    main()
