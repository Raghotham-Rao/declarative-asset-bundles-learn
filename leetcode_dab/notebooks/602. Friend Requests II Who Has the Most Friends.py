# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Problem Description
# MAGIC %md
# MAGIC # 602. Friend Requests II: Who Has the Most Friends
# MAGIC
# MAGIC Write a solution to find the people who have the most friends and the most friends number.
# MAGIC
# MAGIC The test cases are generated so that there is no tie.
# MAGIC
# MAGIC ## Schema: RequestAccepted
# MAGIC
# MAGIC | Column Name   | Type |
# MAGIC | ------------- | ---- |
# MAGIC | requester_id  | int  |
# MAGIC | accepter_id   | int  |
# MAGIC | accept_date   | date |
# MAGIC
# MAGIC In this table, the ID is the auto-increment primary key. `requester_id` and `accepter_id` are foreign keys to the `Person` table. Each row of this table contains a friend request that was accepted, and the date it was accepted.
# MAGIC
# MAGIC ## Sample Data
# MAGIC
# MAGIC | requester_id | accepter_id | accept_date |
# MAGIC | ------------- | ----------- | ----------- |
# MAGIC | 1             | 2           | 2016/06/03  |
# MAGIC | 1             | 3           | 2016/06/08  |
# MAGIC | 2             | 3           | 2016/06/08  |
# MAGIC | 3             | 4           | 2016/06/09  |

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
+--------------+-------------+------------+
| requester_id | accepter_id | accept_date |
+--------------+-------------+------------+
| 8            | 4           | 2016/10/10  |
| 4            | 9           | 2016/10/06  |
| 4            | 10          | 2016/08/11  |
| 4            | 11          | 2016/05/27  |
| 4            | 14          | 2016/11/14  |
| 15           | 4           | 2016/11/29  |
| 4            | 18          | 2016/07/12  |
| 4            | 20          | 2016/07/25  |
| 10           | 13          | 2016/02/01  |
| 10           | 17          | 2016/07/17  |
| 10           | 21          | 2016/02/15  |
| 23           | 10          | 2016/12/14  |
| 10           | 25          | 2016/02/23  |
| 10           | 29          | 2016/06/12  |
| 10           | 30          | 2016/07/28  |
| 10           | 34          | 2016/04/24  |
| 13           | 11          | 2016/09/04  |
| 16           | 11          | 2016/10/09  |
| 11           | 18          | 2016/08/19  |
| 11           | 21          | 2016/12/20  |
| 11           | 24          | 2016/09/28  |
| 27           | 11          | 2016/02/15  |
| 11           | 31          | 2016/01/17  |
| 33           | 11          | 2016/01/28  |
| 14           | 17          | 2016/06/28  |
| 20           | 14          | 2016/01/04  |
| 21           | 14          | 2016/04/09  |
| 14           | 25          | 2016/08/15  |
| 28           | 14          | 2016/01/07  |
| 14           | 29          | 2016/03/27  |
| 33           | 14          | 2016/08/28  |
| 34           | 14          | 2016/02/27  |
| 17           | 19          | 2016/01/11  |
| 17           | 21          | 2016/07/08  |
| 22           | 17          | 2016/04/28  |
| 23           | 17          | 2016/03/21  |
| 17           | 24          | 2016/01/21  |
| 17           | 28          | 2016/02/18  |
| 31           | 17          | 2016/03/30  |
| 17           | 34          | 2016/06/17  |
+--------------+-------------+------------+
'''

schema = '''requester_id: int, accepter_id: int, accept_date: string'''

create_dataframe_and_temp_view(table_string, 'request_accepted', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select id, sum(num) as num
# MAGIC from
# MAGIC ((select requester_id as id, count(*) num
# MAGIC from request_accepted
# MAGIC group by requester_id)
# MAGIC union all
# MAGIC (
# MAGIC     select accepter_id as id, count(*) num
# MAGIC     from request_accepted
# MAGIC     group by accepter_id
# MAGIC ))
# MAGIC group by id
# MAGIC order by num desc
# MAGIC limit 1

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from request_accepted

# COMMAND ----------

# MAGIC %sql
# MAGIC (select requester_id as id, count(*) num
# MAGIC from request_accepted
# MAGIC group by requester_id)
# MAGIC union all
# MAGIC (
# MAGIC     select accepter_id as id, count(*) num
# MAGIC     from request_accepted
# MAGIC     group by accepter_id
# MAGIC )

# COMMAND ----------


