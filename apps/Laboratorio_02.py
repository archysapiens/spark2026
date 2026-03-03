from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Lab02 - CSV") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

df = spark.read.csv(
    "/opt/spark/data/EMPLOYEES_DATA_TABLE.csv",
    header=True,
    inferSchema=True

)

df.show()
df.printSchema()

spark.stop()