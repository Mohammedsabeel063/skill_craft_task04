import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
print("Loading dataset...")

use_cols = ["ID", "Severity", "Start_Time", "Weather_Condition", "Start_Lat", "Start_Lng"]

# Load first 300k rows only to avoid memory issues
df = pd.read_csv("US_Accidents_March23.csv", usecols=use_cols, nrows=300000)

print("Dataset Loaded ✅")
print("Rows:", len(df))
print(df.head())

print("\nMissing Values before cleaning:\n", df.isnull().sum())

df = df.dropna(subset=["Start_Time", "Weather_Condition", "Start_Lat", "Start_Lng"])
print("Rows after cleaning:", len(df))


df["Hour"] = pd.to_datetime(df["Start_Time"]).dt.hour

plt.figure(figsize=(12,6))
sns.countplot(x="Hour", data=df, palette="viridis")
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Accidents")
plt.show()


plt.figure(figsize=(12,6))
top_weather = df["Weather_Condition"].value_counts().iloc[:10].index
sns.countplot(y="Weather_Condition", data=df, order=top_weather, palette="magma")
plt.title("Top 10 Weather Conditions for Accidents")
plt.xlabel("Number of Accidents")
plt.ylabel("Weather Condition")
plt.show()

# -------------------------------
# 5. Accident Severity Analysis
# -------------------------------
plt.figure(figsize=(8,6))
sns.countplot(x="Severity", data=df, palette="coolwarm")
plt.title("Accidents by Severity (1 = Low, 4 = High)")
plt.xlabel("Severity Level")
plt.ylabel("Number of Accidents")
plt.show()

# -------------------------------
# 6. Accident Hotspots (Map)
# -------------------------------
print("Generating accident hotspot map...")

accident_map = folium.Map(location=[df["Start_Lat"].mean(), df["Start_Lng"].mean()], zoom_start=5)

# Use a sample (2000 points) for performance
for _, row in df.sample(2000, random_state=42).iterrows():
    folium.CircleMarker(location=[row["Start_Lat"], row["Start_Lng"]],
                        radius=2, color="red", fill=True).add_to(accident_map)

accident_map.save("accident_hotspots.html")
print("Hotspot map saved as accident_hotspots.html ✅")
