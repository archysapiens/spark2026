from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RemoteSpark") \
    .master("spark://localhost:7077") \
    .getOrCreate()

spark.range(10).show()

spark.stop()