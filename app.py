
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("clothing_demand_supply.csv")

st.title("🧥 Clothing Brands - Demand & Supply Dashboard")

# Show full data
if st.checkbox("Show Raw Dataset"):
    st.dataframe(df)

# Get max/min supply info
max_row = df[df["Supply"] == df["Supply"].max()]
min_row = df[df["Supply"] == df["Supply"].min()]

st.subheader("📈 Max Supply")
st.write(f"**Brand:** {max_row.iloc[0]['Brand']}  \n**Month:** {max_row.iloc[0]['Month']}  \n**Supply:** {max_row.iloc[0]['Supply']}")

st.subheader("📉 Min Supply")
st.write(f"**Brand:** {min_row.iloc[0]['Brand']}  \n**Month:** {min_row.iloc[0]['Month']}  \n**Supply:** {min_row.iloc[0]['Supply']}")

# Line chart by month
st.subheader("📊 Monthly Demand vs Supply per Brand")
brand = st.selectbox("Select Brand", df["Brand"].unique())

filtered = df[df["Brand"] == brand]
fig, ax = plt.subplots()
ax.plot(filtered["Month"], filtered["Demand"], label="Demand", marker="o")
ax.plot(filtered["Month"], filtered["Supply"], label="Supply", marker="o")
ax.set_xlabel("Month")
ax.set_ylabel("Count")
ax.set_title(f"Demand vs Supply for {brand}")
ax.legend()
st.pyplot(fig)

# Overall bar chart
st.subheader("🧾 Total Demand and Supply by Brand")
grouped = df.groupby("Brand")[["Demand", "Supply"]].sum().reset_index()
fig2, ax2 = plt.subplots()
bar_width = 0.35
index = range(len(grouped))
ax2.bar(index, grouped["Demand"], bar_width, label="Demand")
ax2.bar([i + bar_width for i in index], grouped["Supply"], bar_width, label="Supply")
ax2.set_xticks([i + bar_width / 2 for i in index])
ax2.set_xticklabels(grouped["Brand"])
ax2.set_ylabel("Total Count")
ax2.set_title("Brand-wise Total Demand and Supply")
ax2.legend()
st.pyplot(fig2)
