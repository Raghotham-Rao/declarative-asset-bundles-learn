# Databricks notebook source
import pyspark.sql.functions as F

# COMMAND ----------

def cast_to_proper_datatypes(df, schema):
    schema_map = {j[0]: j[1] for j in [i.strip().lower().split(':') for i in schema.split(',')]}
    return df.select(
        *[F.col(k).cast(v) for k, v in schema_map.items()]
    )

def create_dataframe_and_temp_view(table_string, view_name, schema=None):
    ln = 0
    cols = None
    data = []
    for line in table_string.split('\n'):
        # print(ln, line)
        if line.startswith('|'):
            if ln == 0:
                cols = [c.strip() for c in line.split('|')[1:-1]]
            else:
                data_row = [r.strip() for r in line.split('|')[1:-1]]
                data_row = [None if i.lower() == 'null' else i for i in data_row]
                data.append(data_row)
            ln += 1

    df = spark.createDataFrame(data, cols)
    if schema is not None:
        df = cast_to_proper_datatypes(df, schema)
    df.createOrReplaceTempView(view_name)
    return df
