import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("05_Typecasting&TYPE()/internshipProject/internship_project_gncipl/Poject_Gncilp/archive (3).zip")  # Update this line with exact filename


# Select relevant columns and top 10 countries by population
top10 = df.sort_values(by="2022 Population", ascending=False).head(10)

# ---------------- Bar Chart ----------------
plt.figure(figsize=(10,6))
sns.barplot(x="2022 Population", y="Country/Territory", data=top10, palette="rocket")
plt.title("Top 10 Most Populated Countries in 2022", fontsize=16)
plt.xlabel("Population")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

# ---------------- Pie Chart ----------------
plt.figure(figsize=(8,8))
plt.pie(top10["2022 Population"], labels=top10["Country/Territory"], autopct='%1.1f%%', startangle=140)
plt.title("Population Share of Top 10 Countries (2022)", fontsize=16)
plt.axis('equal')
plt.show()
