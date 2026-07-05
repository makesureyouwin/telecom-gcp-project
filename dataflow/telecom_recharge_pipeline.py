import pandas as pd

df = pd.read_csv("oracle_simulation/telecom_recharge.csv")
print("Total Records:", len(df))

df = df[df["status"] == "SUCCESS"]
df.to_csv("telecom_recharge_clean.csv", index=False)

print("telecom_recharge_clean.csv created successfully")