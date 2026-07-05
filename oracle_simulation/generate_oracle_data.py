import pandas as pd
import random
from datetime import datetime

data = []
for i in range(1, 101):
    data.append({
        "subscriber_id": i,
        "recharge_amount": random.choice([10, 20, 50, 100, 200]),
        "circle": random.choice(["chennai", "madurai", "bangalore"]),
        "status": random.choice(["SUCCESS", "FAILED"]),
        "load_date": datetime.now().strftime("%Y-%m-%d")
    })

df = pd.DataFrame(data)
df.to_csv("telecom_recharge.csv", index=False)

print("telecom_recharge.csv created successfully")