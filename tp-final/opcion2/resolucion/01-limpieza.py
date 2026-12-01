import pandas as pd
import numpy as np

df = pd.read_csv("dataset/AB_NYC_2019.csv")

def exploracionInicial(df):
    print("HEAD:")
    print(df.head())
    print("SHAPE:")
    print(df.shape)
    print("INFO:")
    print(df.info())
    print("DESCRIBE:")
    print(df.describe(include="all"))
    print("COLUMNS:")
    print(df.columns)
    print("DTYPES:")
    print(df.dtypes)
    print("NULOS:")
    print(df.isnull().sum())

exploracionInicial(df)

# Limpiamos columna name
df["name"] = df["name"].fillna("Sin nombre")

# Limpiamos host name

df["host_name"] = df["host_name"].fillna("Sin identificar")

# Verificamos que last review, no este mal, sino que nunca tuvieron reseñas

print(df[
    df["last_review"].isnull()
]["number_of_reviews"].value_counts())

# Son lugares que nunca tuvieron reseñas, por ende los conservamos asi

# Reviews per month conserva los mismos valores nulos que last_review
# No es casualidad, a los qu eestan nulos, les ponemos 0

df["reviews_per_month"] = df["reviews_per_month"].fillna(0)

exploracionInicial(df)

# AHora esta ya limpio los datos, los guardamos

df.to_csv("dataset/clean-data/dataset.csv")