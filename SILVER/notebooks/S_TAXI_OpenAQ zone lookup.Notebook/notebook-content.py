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

%pip install geopandas

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import pyspark.sql.functions as sf
from pyspark.sql.types import IntegerType
import geopandas as gpd
import pandas as pd

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.sql("SELECT * FROM B_Lakehouse.dbo.OpenAQ_SENSORS_LOC_raw")
df = df.select("name", "sensorID", "latitude", "longitude").dropDuplicates(["sensorID"]).toPandas()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

gdf_sensors = gpd.GeoDataFrame(
    df,
    geometry=gpd.points_from_xy(df["longitude"], df["latitude"]),
    crs="EPSG:4326"
).to_crs("EPSG:32618")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

gdf_zones = gpd.read_file("/lakehouse/default/Files/NYC_TLC/taxi_zones").to_crs("EPSG:32618")[["LocationID", "zone", "borough", "geometry"]]

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# minx, miny, maxx, maxy = gdf_zones.to_crs("EPSG:4326").total_bounds - box query bounds

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

gdf_merged = gpd.sjoin(gdf_zones, gdf_sensors, how="inner", predicate="contains")[["sensorID", "LocationID", "name", "latitude", "longitude"]]

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_final = spark.createDataFrame(gdf_merged).withColumn("sensorID", sf.col("sensorID").cast(IntegerType()))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_final.write.format("delta").mode("overwrite").saveAsTable("S_Lakehouse.NYC_TLC.sensors_to_zones")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## "taxi_zone_lookup.csv" file processing

# CELL ********************

df_zone_lookup = (spark.read.format("csv")
    .option("header","true")
    .load("Files/NYC_TLC/taxi_zone_lookup.csv")
    .withColumn("LocationID", sf.col("LocationID").cast(IntegerType()))
    .dropDuplicates()
)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_zone_lookup.write.format("delta").mode("overwrite").saveAsTable("S_Lakehouse.NYC_TLC.taxi_zone_lookup")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
