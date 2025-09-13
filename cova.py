import pandas as pd
import os

def cargar_dataset(archivo: str) -> pd.DataFrame:
    """
    Carga un archivo en un DataFrame según su extensión.
    Soporta: CSV, XLSX, JSON, HTML.
    """
    extension = os.path.splitext(archivo)[1].lower()

    if extension == '.csv':
        return pd.read_csv(archivo)
    elif extension == '.xlsx':
        return pd.read_excel(archivo)
    elif extension == '.json':
        return pd.read_json(archivo)
    elif extension == '.html':
        return pd.read_html(archivo)[0]  # devuelve el primer dataframe
    else:
        raise ValueError(f"Formato de archivo no soportado: {extension}")


####################### FUNCIONES DE TRATAMIENTO DE NULOS #######################

def nulos_prom_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    Sustituye valores nulos en columnas numéricas con la media (redondeada a 1 decimal).
    """
    cuantitativas = df.select_dtypes(include=['float64', 'int64', 'float', 'int'])
    cualitativas = df.select_dtypes(include=['object', 'datetime', 'category'])
    cuantitativas = cuantitativas.fillna(round(cuantitativas.mean(), 1))
    return pd.concat([cuantitativas, cualitativas], axis=1)


def nulos_ffill_df(df: pd.DataFrame) -> pd.DataFrame:
    cuantitativas = df.select_dtypes(include=['float64', 'int64', 'float', 'int'])
    cualitativas = df.select_dtypes(include=['object', 'datetime', 'category'])

    # Aplicamos ffill a ambos subconjuntos
    cuantitativas = cuantitativas.fillna(method='ffill')
    cualitativas = cualitativas.fillna(method='ffill')

    # Concatenamos y reordenamos para que quede igual que el df original
    return pd.concat([cuantitativas, cualitativas], axis=1)[df.columns]


def nulos_bfill_df(df: pd.DataFrame) -> pd.DataFrame:
    cuantitativas = df.select_dtypes(include=['float64', 'int64', 'float', 'int'])
    cualitativas = df.select_dtypes(include=['object', 'datetime', 'category'])

    # Aplicamos ffill a ambos subconjuntos
    cuantitativas = cuantitativas.fillna(method='bfill')
    cualitativas = cualitativas.fillna(method='bfill')

    # Concatenamos y reordenamos para que quede igual que el df original
    return pd.concat([cuantitativas, cualitativas], axis=1)[df.columns]


def nulos_str_df(df: pd.DataFrame, valor: str = "Desconocido") -> pd.DataFrame:
    # Seleccionar solo columnas tipo string (object y category)
    cualitativas = df.select_dtypes(include=['object', 'category'])
    cuantitativas = df.select_dtypes(exclude=['object', 'category'])

    # Reemplazar nulos en las cualitativas por el string elegido
    cualitativas = cualitativas.fillna(valor)

    # Concatenar y mantener orden original
    return pd.concat([cuantitativas, cualitativas], axis=1)


def nulos_mediana_df(df: pd.DataFrame) -> pd.DataFrame:
    # Seleccionar columnas numéricas
    cuantitativas = df.select_dtypes(include=['float64', 'int64', 'float', 'int'])
    # Seleccionar columnas no numéricas
    cualitativas = df.select_dtypes(exclude=['float64', 'int64', 'float', 'int'])

    # Rellenar nulos con la mediana en cuantitativas
    cuantitativas = cuantitativas.fillna(cuantitativas.median())

    # Concatenar y mantener el orden original de columnas
    return pd.concat([cuantitativas, cualitativas], axis=1)


def nulos_constante_df(df: pd.DataFrame, valor: float = 0) -> pd.DataFrame:
    # Seleccionar columnas numéricas
    cuantitativas = df.select_dtypes(include=['float64', 'int64', 'float', 'int'])
    # Seleccionar columnas no numéricas
    cualitativas = df.select_dtypes(exclude=['float64', 'int64', 'float', 'int'])

    # Sustituir nulos en cuantitativas con el valor constante
    cuantitativas = cuantitativas.fillna(valor)

    # Concatenar y mantener el orden original
    return pd.concat([cuantitativas, cualitativas], axis=1)


def nulos_por_columna(df: pd.DataFrame) -> pd.DataFrame:
    nulos = df.isnull().sum()
    porcentaje = (nulos / len(df)) * 100
    return pd.DataFrame({"Nulos": nulos, "Porcentaje": porcentaje})


def nulos_dataframe(df: pd.DataFrame) -> int:
    suma = df.isnull().sum().sum()
    return suma


def extraer_filas_impares(df) -> pd.DataFrame:
    #Puede ser 0 o vacio
    df_impar = df[1::2]
    return df_impar