import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset (pretend it's patient trial data)
df = pd.read_csv("clinical_data.csv")

# Plot age distribution
sns.histplot(df["age"], bins=20)
plt.title("Patient Age Distribution")
plt.show()

