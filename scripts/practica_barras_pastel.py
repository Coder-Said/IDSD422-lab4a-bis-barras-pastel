# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_diarias.csv")

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    freq_region = ventas["region"].value_counts()
    prop_region = ventas["region"].value_counts(normalize=True)
    freq_sucursal = ventas["sucursal"].value_counts()
    prop_sucursal = ventas["sucursal"].value_counts(normalize=True)

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    fig, ax = plt.subplots()
    freq_region.plot(kind="bar", ax=ax, color=AZUL, rot=0)
    ax.set_title("Días registrados por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    fig, ax = plt.subplots()
    freq_sucursal.sort_values().plot(kind="barh", ax=ax, color=AZUL)
    ax.set_title("Días registrados por sucursal")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
    media_region = vol_region / freq_region
    media_sucursal = vol_sucursal / freq_sucursal

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------
    miles = FuncFormatter(lambda x, _: f"{x:,.0f}")

    fig, ax = plt.subplots()
    vol_region.plot(kind="bar", ax=ax, color=ORO, rot=0)
    ax.set_title("Volumen de ventas por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(miles)
    guardar(fig, "barras_volumen_region")

    fig, ax = plt.subplots()
    vol_sucursal.sort_values().plot(kind="barh", ax=ax, color=ORO)
    ax.set_title("Volumen de ventas por sucursal")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(left=0)
    ax.xaxis.set_major_formatter(miles)
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots()
    freq_region.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90)
    ax.set_ylabel("")
    ax.set_title("Proporción de días por región")
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots()
    vol_sucursal.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90)
    ax.set_ylabel("")
    ax.set_title("Participación de volumen por sucursal")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------
    tabla_region = pd.DataFrame({
        "dias": freq_region,
        "ventas": vol_region,
        "prop_dias": prop_region,
        "prop_ventas": vol_region / vol_region.sum(),
        "media_dia": media_region,
    })
    tabla_sucursal = pd.DataFrame({
        "dias": freq_sucursal,
        "ventas": vol_sucursal,
        "prop_dias": prop_sucursal,
        "prop_ventas": vol_sucursal / vol_sucursal.sum(),
        "media_dia": media_sucursal,
    })
    print("\nResumen por región:")
    print(tabla_region)
    print("\nResumen por sucursal:")
    print(tabla_sucursal)

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
