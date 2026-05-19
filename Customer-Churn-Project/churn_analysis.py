import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

plt.figure(figsize=(10,6))

sns.countplot(x="PaymentMethod", hue="Churn", data=df)

plt.xticks(rotation=20)

plt.title("Churn by Payment Method")

plt.savefig("payment_method_churn.png")

plt.show()