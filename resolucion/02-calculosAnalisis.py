import pandas as pd

import numpy as np

# Importamos los dataset:

# informacion de los pedidos
orders = pd.read_csv("dataset/clean-data/orders.csv")

# productos incluidos en cada pedido
order_items = pd.read_csv("dataset/clean-data/orders_items.csv")

# informacion de los compradores
customers = pd.read_csv("dataset/clean-data/customers.csv")

# Caracteristicas de los productos
products = pd.read_csv("dataset/clean-data/products.csv")

# informacion de los pagos
payments = pd.read_csv("dataset/clean-data/payments.csv")

# opiniones de los clientes
reviews = pd.read_csv("dataset/clean-data/reviews.csv")

# traduccion de las categorias
categories = pd.read_csv("dataset/clean-data/categories.csv")

# Convertimos las fechas en formato datetime, ya que vienen en texto.

orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])

orders["order_delivered_customer_date"] = pd.to_datetime(orders["order_delivered_customer_date"])

orders["order_estimated_delivery_date"] = pd.to_datetime(orders["order_estimated_delivery_date"])

# combinamos los productos de cada pedido:
ventas_pedido = order_items.groupby("order_id").agg(
    importe_total=("price", "sum"),
    total_flete=("freight_value", "sum"),
    cantidad_productos=("order_item_id","count")
).reset_index()

"""
-groupby("order_id"): agrupamoslos productos por pedido
-sum: sumando los precios y los fletes
-count: contamos cuantos articulos tiene cada pedido
-reset_index: convertimos el indice agrupando nuevamente cada columna
"""

# Ahora agregamos la informacion de los pedidos
ventas = ventas_pedido.merge(
    orders,
    on="order_id",
    how="left"
)

# y agregamos la informacion de los clientes
ventas = ventas.merge(
    customers,
    on="customer_id",
    how="left"
)

# Ya tenemos un unico dataframe que nos permite analizar las ventas
# las fechasy la ubicacion de los compradores

# Calculamos el importe total vendido

print("IMPORTE TOTAL VENDIDO:")

importe_total = ventas["importe_total"].sum()
print(importe_total)

print("----------------------------------------")

# Calcular el promedio de compra por pedido
print("PROMEDIO DE COMPRA POR PEDIDO:")

promedio_compra = ventas["importe_total"].mean()
print(promedio_compra)
print("----------------------------------------")

# Identificar el pedido de mayor importe:
print("PEDIDO DE MAYOR IMPORTE:")

pedido_mayor = ventas.loc[
    ventas["importe_total"].idxmax()
]

print(pedido_mayor)

print("----------------------------------------")

# Identificar el mes de mayor ventas:

# Generamos una columna nueva:
ventas["mes"] = ventas["order_purchase_timestamp"].dt.to_period("M")

# Ahora agrupamos:
ventas_por_mes = ventas.groupby("mes")["importe_total"].sum()

mes_mayores_ventas = ventas_por_mes.idxmax()

print("MES CON MAYORES VENTAS:")

print(mes_mayores_ventas)

print("----------------------------------------")

# CALCULAR CANTIDAD DE PEDIDOS POR MES:
print("CANTIDAD DE PEDIDOS POR MES:")

pedidos_por_mes = ventas.groupby("mes")["order_id"].nunique()

print(pedidos_por_mes)

print("----------------------------------------")

# OBTENER LOS INGRESOS POR CATEGORIA:
print("INGRESOS POR CATEGORIA:")

productos_categorias = products.merge(
    categories,
    on="product_category_name",
    how="left"
)

items_categorias = order_items.merge(
    productos_categorias[
        ["product_id", "product_category_name_english"]
    ],
    on="product_id",
    how="left"
)

ingresos_categoria = items_categorias.groupby(
    "product_category_name_english"
)["price"].sum().sort_values(ascending=False)

print(ingresos_categoria)

print("----------------------------------------")

# ANALISIS DE CLIENTES:

# CALCULAR CLIENTES UNICOS:
print("CLIENTES UNICOS:")

cantidad_clientes = customers["customer_unique_id"].nunique()

print(cantidad_clientes)

print("----------------------------------------")

# Estados con mayor cantidad de clientes:
print("ESTADOS CON MAYOR CANTIDAD DE CLIENTES:")

compradores_estado = customers.groupby(
    "customer_state"
)["customer_unique_id"].nunique().sort_values(
    ascending=False
)

print(compradores_estado)

print("----------------------------------------")

# Promedio de pedidos por cliente
pedidos_cliente = orders.merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left"
)

cantidad_pedidos_cliente = pedidos_cliente.groupby(
    "customer_unique_id"
)["order_id"].nunique()

promedio_pedidos = cantidad_pedidos_cliente.mean()

print(promedio_pedidos)

print("----------------------------------------")

# Identificar clientes que realizaron mas de una compra

print("CLIENTES QUE REALIZARON MAS DE UNA COMPRA:")

clientes_recurrentes = cantidad_pedidos_cliente[
    cantidad_pedidos_cliente > 1
]

print(clientes_recurrentes)

print("----------------------------------------")

# ANALISIS DE PAGOS

# metodos de pagos mas utilizados:

print("METODOS DE PAGOS MAS UTILIZADOS:")

metodos_pago = payments.groupby(
    "payment_type"
)["order_id"].nunique().sort_values(
    ascending=False
)

print(metodos_pago)

print("----------------------------------------")

# porcentaje de utilizacion de cada metodo

print("PORCENTAJE DE UTILIZACION DE CADA METODO:")

porcentaje_pago = (
    metodos_pago / metodos_pago.sum()
) * 100

print(porcentaje_pago.round(3))

print("----------------------------------------")

# Ingresos segun metodo de pago:
print("INGRESOS SEGUN METODO DE PAGO:")

ingresos_pago = payments.groupby(
    "payment_type"
)["payment_value"].sum().sort_values(
    ascending=False
)

print(ingresos_pago)

print("----------------------------------------")

# Analisis de entregas:

# Dias entre la compra y la entrega:

print("PROMEDIO DIAS ENTRE LA COMPRA Y LA ENTREGA:")

ventas["dias_entrega"] = (
    ventas["order_delivered_customer_date"] -
    ventas["order_purchase_timestamp"]
).dt.days

promedio_entrega = ventas["dias_entrega"].mean()

print(promedio_entrega)

print("----------------------------------------")

# tiempo maximo y minimo

print("TIEMPO MAXIMO DE ENTREGA:")

print(ventas["dias_entrega"].max())

print("TIEMPO MINIMO DE ENTREGA:")

print(ventas["dias_entrega"].min())

print("----------------------------------------")

# Identificamos los pedidos entregados tarde

ventas["entrega_tardia"] = (
    ventas["order_delivered_customer_date"] >
    ventas["order_purchase_timestamp"]
)

# Cantidad de pedidos entregados tarde:

print("PEDIDOS ENTREGADOS TARDE:")

pedidos_tardios = ventas["entrega_tardia"].sum()

print(pedidos_tardios)

print("----------------------------------------")

# Porcentaje de entregas tardias:

print("PORCENTAJE DE ENTREGAS TARDIAS:")

pedidos_entregados = ventas[
    ventas["order_delivered_customer_date"].notna()
]

porcentaje_tardios = (
    pedidos_entregados["entrega_tardia"].mean()
) * 100

print(round(porcentaje_tardios, 2), "%")

print("----------------------------------------")

# Analisis de Satisfaccion:

# Promedio de calificaciones:

print("PROMEDIO DE CALIFICACIONES:")

promedio_calificaciones = reviews["review_score"].mean()

print(promedio_calificaciones)

print("----------------------------------------")

# Cantidad de opiniones por puntuacion:

print("OPINIONES POR PUNTUACION:")

opiniones_puntuacion = reviews.grouby(
    "review_score"
)["review_id"].count()

print(opiniones_puntuacion)

print("----------------------------------------")

# Porcentaje de opiones por puntuacion:

porcentaje_opiniones = (
    opiniones_puntuacion / opiniones_puntuacion.sum()
) * 100

print(porcentaje_opiniones.round(2))

print("----------------------------------------")

# Categorias con mejores y peores calificaciones

reviews_ventas = reviews.merge(
    orders[["order_id"]],
    on="order_id",
    how="left"
)

# Unimos productos con sus pedidos

reviews_ventas = reviews_ventas.merge(
    order_items[["order_id", "product_id"]],
    on="order_id",
    how="left"
)

# agregamos las categorias

reviews_ventas = reviews_ventas.merge(
    productos_categorias[
        ["product_id", "product_category_name_english"]
    ],
    on="product_id",
    how="left"
)

# Calculamos elpromedio por categoria:

calificacion_categoria = reviews_ventas.groupby(
    "product_category_name_english"
)["review_score"].mean().sort_values(
    ascending=False
)

print("CATEGORIAS MEJOR CALIFICADAS:")

print(calificacion_categoria.head(10))

print("----------------------------------------")

print("CATEGORIAS PEOR CALIFICADAS:")

print(calificacion_categoria.tail(10))

print("----------------------------------------")

# Relacion entre entrega y satisfaccion:

# Unimos pedidos con opiniones:


entregas_reviews = ventas.merge(
    reviews[["order_id", "review_score"]],
    on="order_id",
    how="inner"
)

# Separamos pedidos tardios y no tardios:
satisfaccion_entregas = entregas_reviews.groupby(
    "entrega_tardia"
)["review_score"].mean()

print("SATISFACCION SEGUN ESTADO DE ENTREGA:")

print(satisfaccion_entregas)

print("----------------------------------------")

# promedio de calificacion de pedidos tardios:

print("PROMEDIO DE CALIFICACION DE PEDIDOS TARDIOS:")

print(satisfaccion_entregas.loc[True])

print("----------------------------------------")

print("PROMEDIO DE CALIFICACION DE PEDIDOS A TIEMPO:")

print(satisfaccion_entregas.loc[False])

print("----------------------------------------")

# ANALISIS ESTADISTICO:
print("ESTADISTICA DE LOS IMPORTES DE LOS PEDIDOS:")

print("MEDIA:")
print(ventas["importe_total"].mean())

print("MEDIANA:")
print(ventas["importe_total"].median())

print("MODA:")
print(ventas["importe_total"].mode())

print("----------------------------------------")

# Estadistica de los tiempos de entrega:

print("ESTADISTICA DE LOS TIEMPOS DE ENTREGA:")

print("MEDIA:")
print(ventas["dias_entrega"].mean())

print("MEDIANA:")
print(ventas["dias_entrega"].median())

print("MODA:")
print(ventas["dias_entrega"].mode())

print("----------------------------------------")

# Desviacion estandar y cuartiles:

print("DESVIACION ESTANDAR:")
print(ventas[importe_total].std())

print("----------------------------------------")

print("CUARTILES:")
print(ventas["importe_total"].quantile([0.25, 0.50, 0.75]))

print("----------------------------------------")

# Deteccion de valores atipicos:

Q1 = ventas["importe_total"].quantile(0.25)

Q3 = ventas["importe_total"].quantile(0.75)

IQR = Q3 - Q1

limite_inferior = Q1 - 1.5 * IQR

limite_superior = Q3 + 1.5 * IQR 

valores_atipicos = ventas[
    (ventas["importe_total"] < limite_inferior) |
    (ventas["importe_total"] > limite_superior)
]

print("CANTIDAD DE VALORES ATIPICOS:")

print(len(valores_atipicos))

# Correlacion entre variables:

# CORRELACION ENTRE VARIABLES

correlacion = ventas[
    ["importe_total", "cantidad_productos", "dias_entrega"]
].corr()

print("MATRIZ DE CORRELACION:")

print(correlacion)