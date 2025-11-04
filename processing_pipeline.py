from synthetic_data.load_synthetic_data import load_synthetic_data
from process_data.aggregate_to_household_level import aggregate_to_household_level

df = load_synthetic_data()
df = aggregate_to_household_level(df)