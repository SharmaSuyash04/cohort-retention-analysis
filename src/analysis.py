import pandas as pd
import matplotlib.pyplot as plt
import os

# Load data
df = pd.read_csv("../data/sample_data.csv")

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

# Create cohort (first purchase month)
df["cohort_month"] = df.groupby("customer_id")["order_date"].transform("min").dt.to_period("M")

# Extract order month
df["order_month"] = df["order_date"].dt.to_period("M")

# Cohort index (months since first purchase)
df["cohort_index"] = (df["order_month"] - df["cohort_month"]).apply(lambda x: x.n)

# Create cohort table
cohort_data = df.groupby(["cohort_month", "cohort_index"])["customer_id"].nunique().reset_index()

# Pivot table
cohort_pivot = cohort_data.pivot(index="cohort_month", columns="cohort_index", values="customer_id")

# Retention calculation
cohort_size = cohort_pivot.iloc[:, 0]
retention = cohort_pivot.divide(cohort_size, axis=0)

# Create outputs folder
os.makedirs("../outputs", exist_ok=True)

# Save retention table
retention.to_csv("../outputs/retention_table.csv")

# Plot heatmap (simple)
plt.figure()
plt.imshow(retention, aspect='auto')
plt.colorbar()
plt.title("Cohort Retention Heatmap")
plt.xlabel("Months Since Acquisition")
plt.ylabel("Cohort")
plt.savefig("../outputs/retention_heatmap.png")

print("Cohort Analysis Complete. Outputs saved.")