from synthetic_data.load_synthetic_data import f_load_synthetic_data
from process_data.aggregate_to_household_level import f_aggregate_to_household_level

df = f_load_synthetic_data()
df = f_aggregate_to_household_level(df)

print(df)