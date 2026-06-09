import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the CSV file
df = pd.read_csv("data.csv")

# Step 2: Show the data
print("=== Student Data ===")
print(df)

# Step 3: Show basic stats
print("\n=== Marks Summary ===")
print(f"Average  : {df['Marks'].mean():.2f}")
print(f"Highest  : {df['Marks'].max()}")
print(f"Lowest   : {df['Marks'].min()}")

print("\n=== Attendance Summary ===")
print(f"Average  : {df['Attendance'].mean():.2f}")
print(f"Highest  : {df['Attendance'].max()}")
print(f"Lowest   : {df['Attendance'].min()}")

# Step 4: Plot a bar chart
plt.bar(df['Name'], df['Marks'], color='steelblue')
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("chart.png")  # saves chart as image
plt.show()

print("\n✅ Chart saved as chart.png")
filename = input("Enter CSV filename: ")
df = pd.read_csv(filename)