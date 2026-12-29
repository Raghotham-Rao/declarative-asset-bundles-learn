# Databricks notebook source
# DBTITLE 1,Problem Description
# MAGIC %md
# MAGIC # 601. Human Traffic of Stadium
# MAGIC
# MAGIC Write a solution to display the records with three or more rows with **consecutive** `id`'s, and the number of `people` is **greater than or equal to 100** for each.
# MAGIC
# MAGIC Return the result table ordered by `visit_date` in ascending order.
# MAGIC
# MAGIC ## Schema: Stadium
# MAGIC
# MAGIC | Column Name | Type |
# MAGIC | ----------- | ---- |
# MAGIC | id          | int  |
# MAGIC | visit_date  | date |
# MAGIC | people      | int  |
# MAGIC
# MAGIC `id` is the primary key for this table. Each row contains the visit date and the number of people on that day.
# MAGIC
# MAGIC ## Sample Data
# MAGIC
# MAGIC | id | visit_date | people |
# MAGIC | -- | ---------- | ------ |
# MAGIC | 1  | 2017-01-01 | 10     |
# MAGIC | 2  | 2017-01-02 | 109    |
# MAGIC | 3  | 2017-01-03 | 150    |
# MAGIC | 4  | 2017-01-04 | 99     |
# MAGIC | 5  | 2017-01-05 | 145    |
# MAGIC | 6  | 2017-01-06 | 1455   |
# MAGIC | 7  | 2017-01-07 | 199    |
# MAGIC | 8  | 2017-01-09 | 188    |

# COMMAND ----------

# DBTITLE 1,Run Utils
# MAGIC %run ./utils

# COMMAND ----------

# DBTITLE 1,Setup Temp View
# MAGIC %md
# MAGIC Use the function `create_dataframe_and_temp_view()` to create a temp view of the sample data for testing with SQL.

# COMMAND ----------

# DBTITLE 1,Create Data
table_string = '''
+------+------------+--------+
| id   | visit_date | people |
+------+------------+--------+
| 1    | 2017-01-01 | 10     |
| 2    | 2017-01-02 | 109    |
| 3    | 2017-01-03 | 150    |
| 4    | 2017-01-04 | 99     |
| 5    | 2017-01-05 | 145    |
| 6    | 2017-01-06 | 1455   |
| 7    | 2017-01-07 | 199    |
| 8    | 2017-01-09 | 188    |
+------+------------+--------+
'''

schema = '''id: int, visit_date: string, people: int'''

create_dataframe_and_temp_view(table_string, 'stadium', schema)

# COMMAND ----------

