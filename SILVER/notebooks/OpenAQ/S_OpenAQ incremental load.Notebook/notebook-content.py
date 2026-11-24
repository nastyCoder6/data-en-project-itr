# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "65d2627a-9e4f-4063-b7ff-748fee4dc732",
# META       "default_lakehouse_name": "B_Lakehouse",
# META       "default_lakehouse_workspace_id": "eaae3c98-2b09-40ae-a50e-1ebe083859a5",
# META       "known_lakehouses": [
# META         {
# META           "id": "329c4b9a-a960-4e82-bd4e-88ed46cadff0"
# META         },
# META         {
# META           "id": "65d2627a-9e4f-4063-b7ff-748fee4dc732"
# META         }
# META       ]
# META     }
# META   }
# META }

# PARAMETERS CELL ********************

start_date = "2026-09-01"
end_date = "2026-09-10"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import pyspark.sql.functions as sf
from pyspark.sql.types import *

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.sql(f"SELECT * FROM B_Lakehouse.dbo.OpenAQ_SENSORS_MES_HOUR_raw WHERE timeFrom >= '{start_date}' AND timeFrom < '{end_date}'")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_clean = df.dropDuplicates().dropna()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_stand = df_clean.select("sensorID", "value", "hasFlags", "name", "units", "timeFrom") \
    .withColumn("sensorId", sf.col("sensorID").cast(IntegerType())) \
    .withColumn("timeLocal", sf.from_utc_timestamp(sf.col("timeFrom"), "America/New_York")) \
    .withColumn("date_key", sf.date_format(sf.col("timeLocal"), "yyyyMMdd").cast(IntegerType())) \
    .withColumn("measure_hour", sf.hour(sf.col("timeLocal"))) \
    .withColumn("measure_date", sf.to_date(sf.col("timeLocal"))) \
     .withColumn("part_of_day", 
                sf.when(sf.col("measure_hour").between(5,11), "Morning")
                  .when(sf.col("measure_hour").between(12,16), "Afternoon")
                  .when(sf.col("measure_hour").between(17,20), "Evening")
                  .otherwise("Night")
                  )

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_stand.write.format("delta")\
    .mode("overwrite")\
    .option("replaceWhere", f"timeFrom >= '{start_date}' AND timeFrom < '{end_date}'")\
    .saveAsTable("S_Lakehouse.OpenAQ.OpenAQ_SENSORS_MES_HOUR_clean")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
