# Databricks notebook source
# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
+-----------+-----------+------------+--------------+
| player_id | device_id | event_date | games_played |
+-----------+-----------+------------+--------------+
| 1         | 2         | 2016-03-01 | 5            |
| 1         | 2         | 2016-03-02 | 6            |
| 2         | 3         | 2017-06-25 | 1            |
| 3         | 1         | 2016-03-02 | 0            |
| 3         | 4         | 2018-07-03 | 5            |
+-----------+-----------+------------+--------------+
'''

schema = '''player_id: int, device_id: int, event_date: date, games_played: int'''

create_dataframe_and_temp_view(table_string, 'Activity', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select 
# MAGIC round(
# MAGIC     sum(
# MAGIC         case when days_after_last_login = 1 and login_id = 2 then 1
# MAGIC         else 0
# MAGIC         end
# MAGIC     ) / count(distinct(player_id)),
# MAGIC     2
# MAGIC ) fraction
# MAGIC from 
# MAGIC (
# MAGIC     select 
# MAGIC         *, 
# MAGIC         datediff(event_date, lag(event_date) over (partition by player_id order by event_date)) days_after_last_login,
# MAGIC         row_number() over (partition by player_id order by event_date) login_id
# MAGIC     from activity
# MAGIC ) a

# COMMAND ----------

# MAGIC %sql
# MAGIC select 
# MAGIC     *,
# MAGIC     case 
# MAGIC     when days_after_last_login = 1 and login_id = 2 then 1
# MAGIC     else 0
# MAGIC     end as is_second_day_login,
# MAGIC     
# MAGIC from 
# MAGIC (
# MAGIC     select 
# MAGIC         *, 
# MAGIC         datediff(event_date, lag(event_date) over (partition by player_id order by event_date)) days_after_last_login,
# MAGIC         row_number() over (partition by player_id order by event_date) login_id
# MAGIC     from activity
# MAGIC ) a
# MAGIC where login_id in (1, 2)