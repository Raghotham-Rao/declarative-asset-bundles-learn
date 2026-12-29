# Databricks notebook source
# MAGIC %md
# MAGIC ### Question
# MAGIC
# MAGIC Table: Activity
# MAGIC
# MAGIC
# MAGIC | Column Name  | Type    |
# MAGIC |--------------|---------|
# MAGIC | player_id    | int     |
# MAGIC | device_id    | int     |
# MAGIC | event_date   | date    |
# MAGIC | games_played | int     |
# MAGIC
# MAGIC
# MAGIC (player_id, event_date) is the primary key of this table.
# MAGIC This table shows the activity of players of some game.
# MAGIC Each row is a record of a player who logged in and played a number of games (possibly 0) before logging out on some day using some device.
# MAGIC  
# MAGIC
# MAGIC Write a SQL query that reports the device that is first logged in for each player.
# MAGIC
# MAGIC The query result format is in the following example:
# MAGIC
# MAGIC Activity table:
# MAGIC
# MAGIC | player_id | device_id | event_date | games_played |
# MAGIC |-----------|-----------|------------|--------------|
# MAGIC | 1         | 2         | 2016-03-01 | 5            |
# MAGIC | 1         | 2         | 2016-05-02 | 6            |
# MAGIC | 2         | 3         | 2017-06-25 | 1            |
# MAGIC | 3         | 1         | 2016-03-02 | 0            |
# MAGIC | 3         | 4         | 2018-07-03 | 5            |
# MAGIC
# MAGIC
# MAGIC Result table:
# MAGIC
# MAGIC | player_id | device_id |
# MAGIC |-----------|-----------|
# MAGIC | 1         | 2         |
# MAGIC | 2         | 3         |
# MAGIC | 3         | 1         |
# MAGIC

# COMMAND ----------

# MAGIC %run ./utils

# COMMAND ----------

table_string = '''
+-----------+-----------+------------+--------------+
| player_id | device_id | event_date | games_played |
+-----------+-----------+------------+--------------+
| 1         | 2         | 2016-03-01 | 5            |
| 1         | 2         | 2016-05-02 | 6            |
| 2         | 3         | 2017-06-25 | 1            |
| 3         | 1         | 2016-03-02 | 0            |
| 3         | 4         | 2018-07-03 | 5            |
+-----------+-----------+------------+--------------+
'''

schema = ''' player_id: int, device_id: int, event_date: date, games_played: int'''

create_dataframe_and_temp_view(table_string, 'Activity', schema)

# COMMAND ----------

# MAGIC %sql
# MAGIC select player_id, device_id from
# MAGIC (select *, row_number() over (partition by player_id order by event_date) login_id 
# MAGIC from activity) a 
# MAGIC where login_id = 1