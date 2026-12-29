# Databricks notebook source
# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
+----+-------+--------+-----------+
| id | name  | salary | managerId |
+----+-------+--------+-----------+
| 1  | Joe   | 70000  | 3         |
| 2  | Henry | 80000  | 4         |
| 3  | Sam   | 60000  | Null      |
| 4  | Max   | 90000  | Null      |
+----+-------+--------+-----------+
'''

schema = '''id: int, name: varchar(50), salary: int, managerId: int'''

create_dataframe_and_temp_view(table_string, 'Employee', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select e.name as employee 
# MAGIC from employee e 
# MAGIC join employee m
# MAGIC on e.managerid = m.id
# MAGIC and e.salary > m.salary