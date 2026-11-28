from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


CARPETA_PROYECTO = Path(r"C:\Users\edwar\OneDrive\Documentos\Documentos\U\Programación\Numpy y matplotlib Equipos Champions")
if not CARPETA_PROYECTO.exists():
    CARPETA_PROYECTO = Path(__file__).resolve().parent

ARCHIVO_ENTRADA = CARPETA_PROYECTO / "equiposChampions.csv"
ARCHIVO_SALIDA = CARPETA_PROYECTO / "tabla_posiciones.csv"
ARCHIVO_GRAFICA = CARPETA_PROYECTO / "puntos_equipos.png"


def main() -> None:
    
    equipos = np.loadtxt(
        ARCHIVO_ENTRADA, delimiter=",", skiprows=1, usecols=0, dtype=str, encoding="utf-8"
    )
    paises = np.loadtxt(
        ARCHIVO_ENTRADA, delimiter=",", skiprows=1, usecols=1, dtype=str, encoding="utf-8"
    )
    datos_numericos = np.loadtxt(
        ARCHIVO_ENTRADA,
        delimiter=",",
        skiprows=1,
        usecols=(2, 3, 4, 5, 6),
        dtype=int,
        encoding="utf-8",
    )

    
    pesos_puntos = np.array([3, 1, 0], dtype=int)
    puntos = datos_numericos[:, 0:3] @ pesos_puntos

    
    goles_favor = datos_numericos[:, 3]
    goles_contra = datos_numericos[:, 4]
    diferencia_goles = goles_favor - goles_contra

    
    tabla = np.column_stack((equipos, paises, puntos, diferencia_goles))
    np.savetxt(
        ARCHIVO_SALIDA,
        tabla,
        delimiter=",",
        header="equipo,pais,puntos,diferencia_goles",
        comments="",
        fmt="%s",
        encoding="utf-8",
    )

    
    orden = np.argsort(-puntos)
    equipos_ordenados = equipos[orden]
    puntos_ordenados = puntos[orden]

    plt.figure(figsize=(12, 6))
    colores = plt.cm.viridis(np.linspace(0.25, 0.85, len(equipos_ordenados)))
    barras = plt.barh(
        equipos_ordenados[::-1],
        puntos_ordenados[::-1],
        color=colores[::-1],
        edgecolor="black",
        linewidth=0.6,
    )

    plt.title("Puntos Obtenidos por Equipo - Champions League", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Puntos", fontsize=11, fontweight="bold")
    plt.ylabel("Equipo", fontsize=11, fontweight="bold")
    plt.grid(axis="x", linestyle="--", alpha=0.5)
    plt.xlim(0, puntos_ordenados.max() + 3)

    for barra in barras:
        ancho = barra.get_width()
        plt.text(
            ancho + 0.3,
            barra.get_y() + barra.get_height() / 2,
            f"{int(ancho)}",
            va="center",
            ha="left",
            fontsize=9,
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig(ARCHIVO_GRAFICA, dpi=300)
    plt.close()
    print(f"Archivos generados en: {CARPETA_PROYECTO}")


if __name__ == "__main__":
    main()