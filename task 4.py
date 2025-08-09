# Install required libraries before running
# pip install kagglehub pandas matplotlib seaborn

import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Define the chunk size (e.g., 100,000 rows at a time)
chunk_size = 100000

# Create an empty list to store processed chunks
dfs = []

# Read the CSV in chunks
for chunk in pd.read_csv(r"C:\Users\Nanduri Srikari\OneDrive\archive\US_Accidents_March23.csv", chunksize=chunk_size):
    # Perform your data processing on the 'chunk'
    # For example, you can select specific columns, filter rows, or clean the data
    # Then, append the processed chunk to your list
    dfs.append(chunk)

# Concatenate all the processed chunks back into a single DataFrame if needed
df = pd.concat(dfs, ignore_index=True)


# Step 3: Data overview
print(df.head())
print(df.info())
print(df.describe())

# Step 4: Preprocessing - keep relevant columns
df['Start_Time'] = pd.to_datetime(df['Start_Time'], format='mixed')
formats = ["%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S"]
df['Start_Time'] = pd.to_datetime(df['Start_Time'], format=formats)
df['Start_Time'] = pd.to_datetime(df['Start_Time'], format="%Y-%m-%d %H:%M:%S.%f", errors='coerce')
# Step 5: Accidents by time of day
df['Hour'] = df['Start_Time'].dt.hour
plt.figure(figsize=(10, 6))
sns.countplot(x='Hour', data=df, palette='coolwarm')
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()
# Step 6: Accidents by weather condition
top_weather = df['Weather_Condition'].value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_weather.values, y=top_weather.index, palette='viridis')
plt.title("Top 10 Weather Conditions During Accidents")
plt.xlabel("Number of Accidents")
plt.ylabel("Weather Condition")
plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.show()

# Step 7: Accident hotspots (Top 10 cities)
top_cities = df['City'].value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_cities.values, y=top_cities.index, palette='magma')
plt.title("Top 10 Accident Hotspot Cities")
plt.xlabel("Number of Accidents")
plt.ylabel("City")
plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.show()

# Step 8: Road condition analysis (using Visibility and Temperature as proxies)
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Visibility(mi)', y='Temperature(F)', data=df.sample(5000), alpha=0.5)
plt.title("Visibility vs Temperature During Accidents")
plt.xlabel("Visibility (miles)")
plt.ylabel("Temperature (°F)")
plt.show()