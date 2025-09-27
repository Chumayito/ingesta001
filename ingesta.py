import pandas as pd
from pymongo import MongoClient
import boto3

# 1. Conexión a MongoDB
client = MongoClient("mongodb://localhost:27017/")  # o tu URL real
db = client["ecommerce_db"]
productos = list(db["productos"].find())

# 2. Convertir a DataFrame y exportar a CSV
df = pd.DataFrame(productos)
df["_id"] = df["_id"].astype(str)
csv_name = "productos.csv"
df.to_csv(csv_name, index=False)

# 3. Subir a S3
s3 = boto3.client("s3")
bucket_name = "tu-bucket"
s3.upload_file(csv_name, bucket_name, f"ingesta/{csv_name}")

print("Ingesta completada y archivo subido a S3")
