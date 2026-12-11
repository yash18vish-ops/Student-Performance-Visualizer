import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(r"students.csv")
print(df.head())

plt.bar(df["Year"],df["Score"])
plt.title("Student Yearly Performance")
plt.xlabel("Year")
plt.ylabel("Score")
plt.ylim(0,100)
plt.grid(False)
plt.show()
