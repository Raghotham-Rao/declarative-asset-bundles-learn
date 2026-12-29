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
| 1  | Joe   | 70000  | 1            |
| 2  | Jim   | 90000  | 1            |
| 3  | Henry | 80000  | 2            |
| 4  | Sam   | 60000  | 2            |
| 5  | Max   | 90000  | 1            |
+----+-------+--------+--------------+
'''

schema = '''id: int, name: varchar(100), salary: int, departmentId: int'''

create_dataframe_and_temp_view(table_string=table_string, view_name='Employee', schema=schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select department, employee, salary
# MAGIC from
# MAGIC (
# MAGIC     select d.name department, e.name employee, e.salary, max(salary) over (partition by d.id) max_dept_salary
# MAGIC     from employee e
# MAGIC     join department d
# MAGIC     on e.departmentId = d.id
# MAGIC ) a
# MAGIC where salary = max_dept_salary