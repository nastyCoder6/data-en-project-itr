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
# META           "id": "65d2627a-9e4f-4063-b7ff-748fee4dc732"
# META         },
# META         {
# META           "id": "329c4b9a-a960-4e82-bd4e-88ed46cadff0"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

from pyspark.sql.types import *
import pyspark.sql.functions as sf
from datetime import date
from datetime import datetime
from dateutil.rrule import rrule, DAILY
from pyspark.sql.window import Window

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.sql("SELECT * FROM B_Lakehouse.dbo.ECB_DAILY_FX_raw")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = df.dropDuplicates()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_clean = df.select(
    sf.col("CURRENCY").alias("currency").cast(CharType(3)), 
    sf.col("CURRENCY_DENOM").alias("currency_denom").cast(CharType(3)),
    sf.to_date(sf.col("TIME_PERIOD")).alias("date"),
    sf.col("OBS_VALUE").alias("currency_rate").cast(DecimalType(7,4)), 
    sf.col("OBS_STATUS"),
   )


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

start_date, end_date = date(1999, 1, 4), date.today()

list_of_days = [d.date() for d in rrule(DAILY, dtstart=start_date, until=end_date)]
calendar = spark.createDataFrame(list_of_days, "date").toDF("date")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

merged = calendar.join(df_clean, "date", "left").withColumns({"currency": sf.lit("USD"), "currency_denom": sf.lit("EUR")})

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

merged = merged.withColumn("carried_forward", sf.when(sf.col("currency_rate").isNull(), True).otherwise(False))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

window = Window.orderBy("date").rowsBetween(Window.unboundedPreceding, Window.currentRow)

df_windowed = merged.withColumn("currency_rate", sf.last(sf.col("currency_rate"), ignorenulls=True).over(window))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_final = df_windowed.withColumn("date_key", sf.date_format(sf.col("date"), "yyyyMMdd")).select("date","currency", "currency_denom", "currency_rate", "date_key", "carried_forward")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_final.write.format("delta").mode("overwrite").option("mergeSchema", "true").saveAsTable("S_Lakehouse.ECB.ECB_DAILY_FX_clean")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
