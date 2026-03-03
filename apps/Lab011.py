from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab1_Spark_Basics") \
    .master("spark://localhost:7077") \
    .getOrCreate()

data = [("Juan", 28), ("Maria", 35), ("Pedro", 40)]

df = spark.createDataFrame(data, ["nombre", "edad"])

df.show()

df.filter(df.edad > 30).show()