# Databricks notebook source
# DBTITLE 1,Title
# MAGIC %md
# MAGIC # 586. Customer Placing the Largest Number of Orders
# MAGIC
# MAGIC Find the customer_number for the customer who has placed the largest number of orders.

# COMMAND ----------

# DBTITLE 1,Run utils
# MAGIC %run ./utils

# COMMAND ----------

# DBTITLE 1,Create sample data
table_string = '''
+--------------+-----------------+
| order_number | customer_number |
+--------------+-----------------+
| 1            | 1               |
| 2            | 2               |
| 3            | 3               |
| 4            | 3               |
| 5            | 3               |
| 6            | 1               |
| 7            | 1               |
| 8            | 3               |
+--------------+-----------------+
'''

schema = '''order_number: int, customer_number: int'''

create_dataframe_and_temp_view(table_string, 'Orders', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select customer_number
# MAGIC from orders
# MAGIC group by customer_number
# MAGIC order by count(*) desc
# MAGIC limit 1

# COMMAND ----------

# MAGIC %md
# MAGIC #### to get the nth highest ordering customer
# MAGIC use offset with limit

# COMMAND ----------

# MAGIC %sql
# MAGIC select customer_number
# MAGIC from orders
# MAGIC group by customer_number
# MAGIC order by count(*) desc
# MAGIC limit 1
# MAGIC offset 1 -- offset is to be equal to n - 1

# COMMAND ----------

