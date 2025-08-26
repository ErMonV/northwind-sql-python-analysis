# Librería nativa de Python para conectarse a bases de datos SQLite.
import sqlite3
# pandas: para leer el resultado de consultas SQL como DataFrames (tablas).
import pandas as pd
# matplotlib.pyplot: para crear gráficos a partir de los datos.
import matplotlib.pyplot as plt
# Path: para manejar rutas de archivos de manera multiplataforma (Windows/Linux/Mac).
from pathlib import Path

# ------------------------------------------------------------
# Resolución de rutas
# ------------------------------------------------------------
HERE = Path(__file__).resolve().parent

# Ruta hacia el archivo de base de datos SQLite.
DB_PATH = HERE.parent / "data" / "northwind.db"
# Resultado: .../northwind-analysis/sqlite/data/northwind.db

# Carpeta donde se guardarán las visualizaciones (gráficos exportados).
OUT_DIR = HERE.parent / "visualizations"
# Resultado: .../northwind-analysis/sqlite/visualizations

# ------------------------------------------------------------
# Función para generar gráfico de ventas por categoría
# ------------------------------------------------------------
def top_categories_sales():
    """
    Consulta las ventas totales por categoría de producto,
    genera un gráfico de barras y lo guarda como imagen PNG.
    """
    # --------------------------------------------------------
    # Consulta SQL:
    # - Une Order Details con Products y Categories.
    # - Calcula las ventas totales = Precio * Cantidad * (1 - Descuento).
    # - Agrupa por nombre de categoría.
    # - Ordena de mayor a menor venta.
    # - ROUND(..., 2) redondea el resultado a 2 decimales.
    # --------------------------------------------------------
    query = """
    SELECT c.CategoryName,
           ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2) AS total_sales
    FROM "Order Details" od
    JOIN Products p ON p.ProductID = od.ProductID
    JOIN Categories c ON c.CategoryID = p.CategoryID
    GROUP BY c.CategoryName
    ORDER BY total_sales DESC;
    """

    # Conexión a la base de datos y ejecución de la consulta.
    # El resultado se convierte automáticamente en un DataFrame de pandas.
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(query, conn)

    # --------------------------------------------------------
    # Crear carpeta de salida si no existe:
 
    # Definir la ruta no garantiza que la carpeta visualizations/ exista en el disco.
    # Si intentas guardar la imagen en una carpeta inexistente, Python lanzará un error.
    # Para evitarlo: OUT_DIR.mkdir(parents=True, exist_ok=True) se asegura de que ese dónde
    # realmente exista antes de intentar guardar.

    # parents=True -> crea todas las carpetas intermedias si hacen falta.
    # exist_ok=True -> no lanza error si la carpeta ya existe.
    # --------------------------------------------------------
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # --------------------------------------------------------
    # Conexión pandas ↔ matplotlib: Crear gráfico de barras con pandas (usa matplotlib implícitamente)
    # - df.plot(...) crea internamente una FIGURA de matplotlib y devuelve un AXES:
    #    - kind="bar" -> gráfico de barras.
    #    - x="CategoryName" -> eje X son las categorías.
    #    - y="total_sales" -> eje Y son las ventas.
    #    legend=False -> ocultar la leyenda (no hace falta).
    # - Esa figura queda como "figura actual" en matplotlib.pyplot (plt).
    # - Luego, plt.tight_layout() y plt.savefig(...) actúan sobre ESA figura actual.
    # --------------------------------------------------------
    ax = df.plot(kind="bar", x="CategoryName", y="total_sales", legend=False)

    # Personalizamos etiquetas para hacer el gráfico presentable (más allá de los nombres de columnas).
    ax.set_title("Ventas por categoría")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Ventas (USD)")

    # Ajusta márgenes para que no se corten etiquetas/títulos en la imagen final.
    plt.tight_layout()

    # Guardar el gráfico como imagen PNG en la carpeta OUT_DIR.
    plt.savefig(OUT_DIR / "sales_by_category.png")

    # Mensaje en consola para confirmar que se guardó el gráfico.
    print("Gráfico guardado en visualizations/sales_by_category.png")

# ------------------------------------------------------------
# Punto de entrada del script
# ------------------------------------------------------------
if __name__ == "__main__":
    # Ejecutamos la función para generar el gráfico.
    top_categories_sales()
