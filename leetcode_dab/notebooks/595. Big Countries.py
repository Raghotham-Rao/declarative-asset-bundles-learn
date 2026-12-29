# Databricks notebook source
# DBTITLE 1,Title
# MAGIC %md
# MAGIC # 595. Big Countries
# MAGIC
# MAGIC Find the name, population, and area of countries that are "big" — area >= 3,000,000 or population >= 25,000,000.

# COMMAND ----------

# DBTITLE 1,Run utils
# MAGIC %run ./utils

# COMMAND ----------

# DBTITLE 1,Create sample data
table_string = '''
+-------------+-----------+---------+------------+--------------+
| name        | continent | area    | population | gdp          |
+-------------+-----------+---------+------------+--------------+
| Afghanistan | Asia      | 652230  | 25500100   | 20343000000  |
| Albania     | Europe    | 28748   | 2831741    | 12960000000  |
| Algeria     | Africa    | 2381741 | 37100000   | 188681000000 |
| Andorra     | Europe    | 468     | 78115      | 3712000000   |
| Angola      | Africa    | 1246700 | 20609294   | 100990000000 |
+-------------+-----------+---------+------------+--------------+
'''

schema = '''name: string, continent: string, area: int, population: int, gdp: long'''

create_dataframe_and_temp_view(table_string, 'World', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select name, population, area 
# MAGIC from world
# MAGIC where population >= 25000000
# MAGIC or area >= 3000000