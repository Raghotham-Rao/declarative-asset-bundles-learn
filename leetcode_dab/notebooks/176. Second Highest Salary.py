# Databricks notebook source
# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
| id | salary |
| -- | ------ |
| 1  | 100    |
| 2  | 100    |
| 3  | 100    |
| 4  | 400    |
| 5  | 500    |
'''
create_dataframe_and_temp_view(table_string, 'employee')

# COMMAND ----------

# MAGIC %sql
# MAGIC select (select salary from
# MAGIC (select salary, dense_rank() over (partition by null order by salary desc) as rnk
# MAGIC from employee) a 
# MAGIC where rnk = 2) as SecondHighestSalary

# COMMAND ----------

# DBTITLE 1,using offset and limit
# MAGIC %sql
# MAGIC select (
# MAGIC     select distinct salary
# MAGIC     from employee
# MAGIC     limit 1
# MAGIC     offset 1
# MAGIC ) as SecondHighestSalary