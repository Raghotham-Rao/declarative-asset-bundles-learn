# Databricks notebook source
# DBTITLE 1,Run utils
# MAGIC %run ./utils

# COMMAND ----------

# DBTITLE 1,Instructions
# MAGIC %md
# MAGIC    
# MAGIC ## Instructions
# MAGIC
# MAGIC Use the `create_dataframe_and_temp_view()` function to create a temporary view of the data you need for testing with SQL.
# MAGIC
# MAGIC Example:
# MAGIC ```
# MAGIC table_string = '''
# MAGIC +----+------+
# MAGIC | id | name |
# MAGIC +----+------+
# MAGIC | 1  | Will |
# MAGIC +----+------+
# MAGIC '''
# MAGIC
# MAGIC schema = '''id: int, name: string'''
# MAGIC
# MAGIC create_dataframe_and_temp_view(table_string, 'view_name', schema)
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,Create sample data
table_string = '''
+----+------+------------+
| id | name | referee_id |
+----+------+------------+
| 1  | Will | null       |
| 2  | Jane | null       |
| 3  | Alex | 2          |
| 4  | Bill | null       |
| 5  | Zack | 1          |
| 6  | Mark | 2          |
+----+------+------------+
'''

schema = '''id: int, name: string, referee_id: int'''

create_dataframe_and_temp_view(table_string, 'Customer', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select name from customer where referee_id <> 2 or referee_id is null