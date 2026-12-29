# Databricks notebook source
# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
+----+-----------+-----------+---------+---------------------+------------+
| id | client_id | driver_id | city_id | status              | request_at |
+----+-----------+-----------+---------+---------------------+------------+
| 1  | 1         | 10        | 1       | completed           | 2013-10-01 |
| 2  | 2         | 11        | 1       | cancelled_by_driver | 2013-10-01 |
| 3  | 3         | 12        | 6       | completed           | 2013-10-01 |
| 4  | 4         | 13        | 6       | cancelled_by_client | 2013-10-01 |
| 5  | 1         | 10        | 1       | completed           | 2013-10-02 |
| 6  | 2         | 11        | 6       | completed           | 2013-10-02 |
| 7  | 3         | 12        | 6       | completed           | 2013-10-02 |
| 8  | 2         | 12        | 12      | completed           | 2013-10-03 |
| 9  | 3         | 10        | 12      | completed           | 2013-10-03 |
| 10 | 4         | 13        | 12      | cancelled_by_driver | 2013-10-03 |
+----+-----------+-----------+---------+---------------------+------------+
'''

schema = '''id: int, client_id: int, driver_id: int, city_id: int, status: string, request_at: string'''

create_dataframe_and_temp_view(table_string, 'trips', schema)

# COMMAND ----------

table_string = '''
+----------+--------+--------+
| users_id | banned | role   |
+----------+--------+--------+
| 1        | No     | client |
| 2        | Yes    | client |
| 3        | No     | client |
| 4        | No     | client |
| 10       | No     | driver |
| 11       | No     | driver |
| 12       | No     | driver |
| 13       | No     | driver |
+----------+--------+--------+
'''

schema = '''users_id: int, banned: string, role: string'''

create_dataframe_and_temp_view(table_string, 'users', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC     select 
# MAGIC     request_at, 
# MAGIC     round(sum(
# MAGIC         case 
# MAGIC         when status like 'cancelled%' then 1
# MAGIC         else 0
# MAGIC         end
# MAGIC     ) / count(*), 2) as cancel_pct
# MAGIC from 
# MAGIC (
# MAGIC     select t.*
# MAGIC     from trips t
# MAGIC     join 
# MAGIC     (
# MAGIC         select * from `users` where role = 'driver' and banned = 'No'
# MAGIC     ) d
# MAGIC     on t.driver_id = d.users_id
# MAGIC     join
# MAGIC     (
# MAGIC         select * from `users` where role = 'client' and banned = 'No'
# MAGIC     ) c
# MAGIC     on t.client_id = c.users_id
# MAGIC     where t.request_at in ('2013-10-01', '2013-10-02', '2013-10-03')
# MAGIC ) a
# MAGIC group by request_at

# COMMAND ----------

# MAGIC %sql
# MAGIC +-----------+-----------+------------+--------------+
# MAGIC | player_id | device_id | event_date | games_played |
# MAGIC +-----------+-----------+------------+--------------+
# MAGIC | 1         | 2         | 2016-03-01 | 5            |
# MAGIC | 1         | 2         | 2016-05-02 | 6            |
# MAGIC | 2         | 3         | 2017-06-25 | 1            |
# MAGIC | 3         | 1         | 2016-03-02 | 0            |
# MAGIC | 3         | 4         | 2018-07-03 | 5            |
# MAGIC +-----------+-----------+------------+--------------+