# Databricks notebook source
# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
+----+------------+-------------+
| id | recordDate | temperature |
+----+------------+-------------+
| 1  | 2000-12-14 | 3           |
| 2  | 2000-12-16 | 5           |
+----+------------+-------------+
'''

schema_string = '''id: int, recordDate: date, temperature: int'''

create_dataframe_and_temp_view(table_string, 'Weather', schema_string)

# COMMAND ----------

# MAGIC %sql
# MAGIC select id
# MAGIC from
# MAGIC (
# MAGIC     select
# MAGIC         *, 
# MAGIC         lag(temperature) over (partition by null order by recorddate) prev_temp,
# MAGIC         max(temperature) over (partition by null order by recorddate rows between unbounded preceding and current row) running_max,
# MAGIC         date_diff(recordDate, lag(recorddate) over (partition by null order by recorddate)) as date_difference
# MAGIC     from weather
# MAGIC ) a
# MAGIC where running_max = temperature
# MAGIC and running_max > prev_temp
# MAGIC and date_difference = 1
# MAGIC and prev_temp is not null

# COMMAND ----------

# MAGIC %sql
# MAGIC select 
# MAGIC     *, 
# MAGIC     max(temperature) over (partition by null order by recorddate rows between unbounded preceding and current row) running_max,
# MAGIC     date_diff(day, lag(recorddate) over (partition by null order by recorddate), recordDate) as date_difference
# MAGIC from weather

# COMMAND ----------

