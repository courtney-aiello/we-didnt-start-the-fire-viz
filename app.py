import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Set style
sns.set(style="whitegrid")

# Load datasets
df = pd.read_csv("Billy_Joel_Timeline_1949_1989.csv")
modern_df = pd.read_csv("Modern_Timeline_2020_2024.csv")

# Add era and decade columns
df["Decade"] = (df["Year"] // 10) * 10
df["Era"] = "Original (1949-1989)"

modern_df["Decade"] = (modern_df["Year"] // 10) * 10
modern_df["Era"] = "Modern (2020-2024)"

# Combine datasets
combined_df = pd.concat([df, modern_df], ignore_index=True)

# Category Comparison
st.title("'We Didn't Start the Fire' Comparison")
st.markdown("Historical references vs. modern events (2020-2024) from Billy Joel's 'We Didn't Start the Fire' ")

st.subheader("Category Breakdown")

# Group for category chart
category_era_counts = (
    combined_df.groupby(["Category", "Era"])
    .size()
    .reset_index(name="Count")
)

# Plot: Bar chart by category and era
fig1, ax1 = plt.subplots(figsize=(9, 6))
sns.barplot(data=category_era_counts, x="Count", y="Category", hue="Era", palette="Set2", ax=ax1)
ax1.set_title("Category Breakdown: Original vs. Modern")
ax1.set_xlabel("Number of References")
ax1.set_ylabel("Category")
st.pyplot(fig1)

# Raw Data Table
with st.expander("Raw Data"):
    st.dataframe(combined_df.sort_values("Year"))
