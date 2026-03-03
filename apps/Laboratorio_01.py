from pyspark.sql import SparkSession

# Crear SparkSession
spark = SparkSession.builder \
    .appName("Lab01 - SparkSession") \
    .master("local[*]") \
    .getOrCreate()

# Datos locales
data = [
    (1, "Ana", 25),
    (2, "Luis", 30),
    (3, "Maria", 22)
]

columns = ["id", "nombre", "edad"]

# Crear DataFrame
df = spark.createDataFrame(data, columns)

df.show()
df.printSchema()
df.explain()

spark.stop()