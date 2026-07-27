import pandas as pd

machines = pd.read_csv("data/raw/machines.csv")

print("Total rows:", len(machines))
print("Unique machine IDs:", machines["machine_id"].nunique())
print("Duplicate IDs:")
print(machines[machines["machine_id"].duplicated(keep=False)])