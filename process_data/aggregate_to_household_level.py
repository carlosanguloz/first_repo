import polars as pl
import numpy as np

def f_aggregate_to_household_level(df: pl.DataFrame):
    """
    Processes a Polars DataFrame and returns a
    Polars DataFrame aggregated to household level.
    """
    processed_df = (df.group_by("household_id")
     .agg([
         pl.count("person").alias("size_hh"),
         pl.mean("age").alias("mean_age"),
         pl.min("age").alias("min_age"),
         pl.max("age").alias("max_age"),
         pl.col("person")
         .filter(pl.col("age") <= 17)
         .count()
         .alias("nr_children"),
         pl.sum("female").alias("nr_female"),
         pl.mean("income").alias("mean_income"),
         pl.sum("income").alias("total_income"),
         pl.col("female")
         .filter(pl.col("income") == pl.col("income").max())
         .last()
         .alias("main_earner_female")
     ])
     .sort("household_id"))
    return processed_df