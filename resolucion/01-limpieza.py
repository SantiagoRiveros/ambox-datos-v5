import pandas as pd
import numpy as np

# informacion de los pedidos
orders = pd.read_csv("dataset/olist_orders_dataset.csv")

# productos incluidos en cada pedido
order_items = pd.read_csv("dataset/olist_order_items_dataset.csv")

# informacion de los compradores
customers = pd.read_csv("dataset/olist_customers_dataset.csv")

# Caracteristicas de los productos
products = pd.read_csv("dataset/olist_products_dataset.csv")

# informacion de los pagos
payments = pd.read_csv("dataset/olist_order_payments_dataset.csv")

# opiniones de los clientes
reviews = pd.read_csv("dataset/olist_order_reviews_dataset.csv")

# traduccion de las categorias
categories = pd.read_csv("dataset/product_category_name_translation.csv")

# Crear un diccionario con los dataset:

tablas = {
    "orders": orders,
    "order_items": order_items,
    "customers": customers,
    "products": products,
    "payments": payments,
    "reviews": reviews,
    "categories": categories
}

# Vamos a crear un bucle y recorrer todo:

def evaluarTablas():
    for nombre, df in tablas.items():
        print("\nTabla:", nombre)
        print("Dimensiones:", df.shape)
        print("Duplicados:", df.duplicated().sum())
        print("Valores nulos:")
        print(df.isnull().sum())


evaluarTablas()

""" 
Tabla: orders
Dimensiones: (99441, 8)
Duplicados: 0
Valores nulos:
order_id                            0
customer_id                         0
order_status                        0
order_purchase_timestamp            0
order_approved_at                 160
order_delivered_carrier_date     1783
order_delivered_customer_date    2965
order_estimated_delivery_date       0
dtype: int64

Tabla: order_items
Dimensiones: (112650, 7)
Duplicados: 0
Valores nulos:
order_id               0
order_item_id          0
product_id             0
seller_id              0
shipping_limit_date    0
price                  0
freight_value          0
dtype: int64

Tabla: customers
Dimensiones: (99441, 5)
Duplicados: 0
Valores nulos:
customer_id                 0
customer_unique_id          0
customer_zip_code_prefix    0
customer_city               0
customer_state              0
dtype: int64

Tabla: products
Dimensiones: (32951, 9)
Duplicados: 0
Valores nulos:
product_id                      0
product_category_name         610
product_name_lenght           610
product_description_lenght    610
product_photos_qty            610
product_weight_g                2
product_length_cm               2
product_height_cm               2
product_width_cm                2
dtype: int64

Tabla: payments
Dimensiones: (103886, 5)
Duplicados: 0
Valores nulos:
order_id                0
payment_sequential      0
payment_type            0
payment_installments    0
payment_value           0
dtype: int64

Tabla: reviews
Dimensiones: (99224, 7)
Duplicados: 0
Valores nulos:
review_id                      0
order_id                       0
review_score                   0
review_comment_title       87656
review_comment_message     58247
review_creation_date           0
review_answer_timestamp        0
dtype: int64

Tabla: categories
Dimensiones: (71, 2)
Duplicados: 0
Valores nulos:
product_category_name            0
product_category_name_english    0
dtype: int64
"""

# Vamos a investigar de la tabla orders los faltantes:
print("----------------------------------------")
print(orders[
    orders["order_approved_at"].isnull()
]["order_status"].value_counts())

""" 
order_status
canceled     141
delivered     14
created        5
Name: count, dtype: int64

Conservamos los valores null de orders
"""

# Tenemos 610 productos sin categoria y sin informacion descriptiva

# Veamos alguno de los nulos:

print(products[
    products["product_category_name"].isnull()
].head(10))

print(products[
    products["product_category_name"].isnull()
].isnull().sum())

# Podemos reemplazar la categoria faltante por una que indique que no conocemos su clasificacion

products["product_category_name"] = (
    products["product_category_name"]
    .fillna("sin_categoria")
)

# Ahora limpiamos la tabla review
reviews["review_comment_title"] = (
    reviews["review_comment_title"].fillna("")
)

reviews["review_comment_message"] = (
    reviews["review_comment_message"].fillna("")
)

tablas = {
    "orders": orders,
    "order_items": order_items,
    "customers": customers,
    "products": products,
    "payments": payments,
    "reviews": reviews,
    "categories": categories
}

evaluarTablas()

orders.to_csv("dataset/clean-data/orders.csv")

order_items.to_csv("dataset/clean-data/orders_items.csv")

customers.to_csv("dataset/clean-data/customers.csv")

products.to_csv("dataset/clean-data/products.csv")

payments.to_csv("dataset/clean-data/payments.csv")

reviews.to_csv("dataset/clean-data/reviews.csv")

categories.to_csv("dataset/clean-data/categories.csv")

