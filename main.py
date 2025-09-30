from pyspark.sql import SparkSession
from pyspark import SparkContext

def dataFr():
    spark = SparkSession.builder.appName("AppSimple").getOrCreate()
    data = [("Diego", 35), ("Paula", 30), ("Amanda", 26)]
    df = spark.createDataFrame(data, ["Name", "Age"])

    df.show()
    spark.stop()

def paralize():
    sc = SparkContext("local", "RDD Exemplo")
    number_rdd = sc.parallelize([1,2,3,4,5])
    collected_numbers = number_rdd.collect()

    print(collected_numbers)
    sc.stop()


def main():
    dataFr()
    paralize()

if __name__ == "__main__":
    main()
