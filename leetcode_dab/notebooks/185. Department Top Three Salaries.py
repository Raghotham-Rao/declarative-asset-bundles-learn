# Databricks notebook source
# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
+----+-------+
| id | name  |
+----+-------+
| 1  | IT    |
| 2  | Sales |
+----+-------+
'''

schema = '''id: int, name: varchar(25)'''

create_dataframe_and_temp_view(table_string=table_string, view_name='Department', schema=schema)

# COMMAND ----------

table_string = '''
+----+-------+--------+--------------+
| id | name  | salary | departmentId |
+----+-------+--------+--------------+
| 1  | Joe   | 85000  | 1            |
| 2  | Henry | 80000  | 2            |
| 3  | Sam   | 60000  | 2            |
| 4  | Max   | 90000  | 1            |
| 5  | Janet | 69000  | 1            |
| 6  | Randy | 85000  | 1            |
| 7  | Will  | 70000  | 1            |
+----+-------+--------+--------------+
'''

schema = '''id: int, name: varchar(100), salary: int, departmentId: int'''

create_dataframe_and_temp_view(table_string=table_string, view_name='Employee', schema=schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select department, employee, salary
# MAGIC from(
# MAGIC     select 
# MAGIC         d.name as department, 
# MAGIC         e.name as employee, e.salary, 
# MAGIC         dense_rank() over (partition by d.id order by e.salary desc) as salary_rank
# MAGIC     from employee e 
# MAGIC     join department d
# MAGIC     on e.departmentId = d.id
# MAGIC ) a
# MAGIC where salary_rank <= 3

# COMMAND ----------

