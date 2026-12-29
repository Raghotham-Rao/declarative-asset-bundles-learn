# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# DBTITLE 1,Run utils
# MAGIC %run ./utils

# COMMAND ----------

# DBTITLE 1,Problem Description
# MAGIC %md
# MAGIC # 596. Classes With at Least 5 Students
# MAGIC
# MAGIC Find all the classes that have at least five students.

# COMMAND ----------

# DBTITLE 1,Instructions
# MAGIC %md
# MAGIC Use the function `create_dataframe_and_temp_view()` to create a temp view of the data you need for testing your SQL solution.

# COMMAND ----------

# DBTITLE 1,Create sample data
table_string = '''
+---------+----------+
| student | class    |
+---------+----------+
| A       | Math     |
| B       | English  |
| C       | Math     |
| D       | Biology  |
| E       | Math     |
| F       | Computer |
| G       | Math     |
| H       | Math     |
| I       | Math     |
+---------+----------+
'''

schema = '''student: string, class: string'''

create_dataframe_and_temp_view(table_string, 'Courses', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select class
# MAGIC from courses
# MAGIC group by class 
# MAGIC having count(*) >= 5