# Importamos el conector nativo de SQLite para Python.
import sqlite3
# Importamos pandas: librería para análisis de datos en Python.
# Con pandas representamos tablas en un objeto llamado DataFrame (muy parecido a una hoja de Excel):
# - Tiene filas y columnas con nombres.
# - Permite ordenar, filtrar, agrupar y calcular estadísticas de manera muy eficiente.
import pandas as pd
# Importamos Path para construir rutas de archivos de forma robusta (independiente del SO).
from pathlib import Path

# ------------------------------------------------------------
# Resolución de rutas
# ------------------------------------------------------------
# __file__  -> ruta del archivo Python actual (este script).
# resolve() -> convierte la ruta a absoluta (sin ".." ni "./").
# parent    -> carpeta contenedora del archivo.
HERE = Path(__file__).resolve().parent
# Ejemplo: .../northwind-analysis/sqlite/src

# Armamos la ruta hacia la base de datos:
# Subimos un nivel (../) desde src hasta sqlite y luego entramos a data/northwind.db.
DB_PATH = HERE.parent / "data" / "northwind.db"
# Resultado esperado:
# .../northwind-analysis/sqlite/data/northwind.db

# ------------------------------------------------------------
# Función utilitaria para ejecutar una consulta y devolver DataFrame
# ------------------------------------------------------------
def fetch_df(query: str) -> pd.DataFrame:
    """
    Ejecuta la consulta SQL dada (query) contra la base SQLite en DB_PATH
    y devuelve el resultado como un pandas.DataFrame.
    """

    # sqlite3.connect(DB_PATH) abre una conexión al archivo de base de datos .db
    # -> "conn" es como el "puente" entre Python y SQLite.
    # Se recomienda usar 'with' para que la conexión se cierre automáticamente al terminar.
    with sqlite3.connect(DB_PATH) as conn:
        # pd.read_sql_query(query, conn):
        # - Ejecuta la consulta SQL sobre la conexión (conn).
        # - Recupera los resultados y los guarda directamente en un DataFrame.
        # Ventajas:
        #   • No necesitas hacer fetchall() ni transformar los resultados manualmente.
        #   • Obtienes un DataFrame listo para análisis (filtrar, agrupar, graficar, etc.).
        return pd.read_sql_query(query, conn)

# Punto de entrada del script: solo se ejecuta si corres este archivo directamente
# (p. ej.: python sqlite/src/run_query.py). Si lo importas desde otro módulo, no se ejecuta.
if __name__ == "__main__":
    # --------------------------------------------------------
    # Consulta de ejemplo:
    #  - Une detalles de pedidos (Order Details) con productos (Products).
    #  - Suma las unidades vendidas por cada producto.
    #  - Ordena de mayor a menor y muestra los 10 más vendidos.
    # --------------------------------------------------------
    q = """
    SELECT p.ProductName,
           SUM(od.Quantity) AS units_sold
    FROM "Order Details" od
    JOIN Products p ON p.ProductID = od.ProductID
    GROUP BY p.ProductName
    ORDER BY units_sold DESC
    LIMIT 10;
    """

    # Ejecutamos la consulta y recibimos el resultado como DataFrame.
    df = fetch_df(q)

    # Imprimimos el DataFrame en consola.
    # Ejemplo de salida (columnas + filas, como tabla en texto):
    #       ProductName     units_sold
    # 0     Chai                 1000
    # 1     Chang                 950
    # 2     Aniseed Syrup         900
    print(df)
