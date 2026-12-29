# Databricks notebook source
# DBTITLE 1,Run Utils
# MAGIC %run ./utils

# COMMAND ----------

# DBTITLE 1,Problem Description
# MAGIC %md
# MAGIC # 585. Investments in 2016
# MAGIC
# MAGIC Write a solution to report the sum of all total investment values in 2016 `tiv_2016`, for all policyholders who:
# MAGIC
# MAGIC 1. have the same `tiv_2015` value as one or more other policyholders, and
# MAGIC 2. are not located in the same city as any other policyholder (i.e., the `(lat, lon)` attribute pairs must be unique).
# MAGIC
# MAGIC Round `tiv_2016` to two decimal places.
# MAGIC
# MAGIC ## Schema: Insurance
# MAGIC
# MAGIC | Column Name | Type  |
# MAGIC | ----------- | ----- |
# MAGIC | pid         | int   |
# MAGIC | tiv_2015    | float |
# MAGIC | tiv_2016    | float |
# MAGIC | lat         | float |
# MAGIC | lon         | float |
# MAGIC
# MAGIC `pid` is the primary key for this table. Each row contains information about one policy where:
# MAGIC - `pid` is the policyholder's policy ID.
# MAGIC - `tiv_2015` is the total investment value in 2015 and `tiv_2016` is the total investment value in 2016.
# MAGIC - `lat` is the latitude of the policy holder's city. It's guaranteed that `lat` is not NULL.
# MAGIC - `lon` is the longitude of the policy holder's city. It's guaranteed that `lon` is not NULL.
# MAGIC
# MAGIC ## Sample Data
# MAGIC
# MAGIC | pid | tiv_2015 | tiv_2016 | lat | lon |
# MAGIC | --- | -------- | -------- | --- | --- |
# MAGIC | 1   | 10       | 5        | 10  | 10  |
# MAGIC | 2   | 20       | 20       | 20  | 20  |
# MAGIC | 3   | 10       | 30       | 20  | 20  |
# MAGIC | 4   | 10       | 40       | 40  | 40  |

# COMMAND ----------

# DBTITLE 1,Setup Temp View
# MAGIC %md
# MAGIC Use the function `create_dataframe_and_temp_view()` to create a temp view of the sample data for testing with SQL.

# COMMAND ----------

# DBTITLE 1,Create Data
table_string = '''
+-----+----------+----------+-----+-----+
| pid | tiv_2015 | tiv_2016 | lat | lon |
+-----+----------+----------+-----+-----+
| 1   | 224.17   | 952.73   | 32.4 | 20.2 |
| 2   | 224.17   | 900.66   | 52.4 | 32.7 |
| 3   | 824.61   | 645.13   | 72.4 | 45.2 |
| 4   | 424.32   | 323.66   | 12.4 | 7.7  |
| 5   | 424.32   | 282.9    | 12.4 | 7.7  |
| 6   | 625.05   | 243.53   | 52.5 | 32.8 |
| 7   | 424.32   | 968.94   | 72.5 | 45.3 |
| 8   | 624.46   | 714.13   | 12.5 | 7.8  |
| 9   | 425.49   | 463.85   | 32.5 | 20.3 |
| 10  | 624.46   | 776.85   | 12.4 | 7.7  |
| 11  | 624.46   | 692.71   | 72.5 | 45.3 |
| 12  | 225.93   | 933      | 12.5 | 7.8  |
| 13  | 824.61   | 786.86   | 32.6 | 20.3 |
| 14  | 824.61   | 935.34   | 52.6 | 32.8 |
+-----+----------+----------+-----+-----+
'''

schema = '''pid: int, tiv_2015: float, tiv_2016: float, lat: float, lon: float'''

create_dataframe_and_temp_view(table_string, 'insurance', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select round(sum(tiv_2016), 2) as tiv_2016 
# MAGIC from 
# MAGIC (
# MAGIC     select 
# MAGIC         *,
# MAGIC         count(*) over (partition by lat, lon) as area_insurers,
# MAGIC         count(*) over (partition by tiv_2015) as insurers_with_same_2015_tiv
# MAGIC     from insurance
# MAGIC ) a
# MAGIC where area_insurers = 1 and insurers_with_same_2015_tiv > 1

# COMMAND ----------

