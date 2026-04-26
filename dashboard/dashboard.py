import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import os

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="E-Commerce Performance Dashboard", layout="wide")

# --- LOAD DATA (Dengan Perbaikan Path agar tidak FileNotFoundError) ---
@st.cache_data
def load_data():
    # Mengambil path folder tempat script ini berada
    current_dir = os.path.dirname(os.path.realpath(__file__))
    file_path = os.path.join(current_dir, "main_data.csv")
    
    if not os.path.exists(file_path):
        st.error(f"File {file_path} tidak ditemukan! Pastikan file CSV ada di folder yang sama dengan dashboard.py")
        return pd.DataFrame()

    df = pd.read_csv(file_path)
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])
    return df

all_df = load_data()

# Cek jika data kosong
if all_df.empty:
    st.stop()

# --- SIDEBAR (FILTER) ---
with st.sidebar:
    st.title("E-Commerce Dashboard")
    st.image("https://github.com/dicodingacademy/assets/raw/main/logo.png")
    
    min_date = all_df["order_purchase_timestamp"].min()
    max_date = all_df["order_purchase_timestamp"].max()
    
    start_date, end_date = st.date_input(
        label='Rentang Waktu Analysis',
        min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date]
    )

# Filter Dataset
main_df = all_df[(all_df["order_purchase_timestamp"] >= str(start_date)) & 
                 (all_df["order_purchase_timestamp"] <= str(end_date))]

# --- HEADER ---
st.header('🛍️ E-Commerce Public Analysis Dashboard')

# --- BAGIAN 1: REVENUE PER KATEGORI (Kembali ke Palet Viridis) ---
st.subheader("Top Product Categories by Revenue")
top_category_revenue = main_df.groupby("product_category_name_english")["price"].sum().sort_values(ascending=False).head(10).reset_index()

fig, ax = plt.subplots(figsize=(16, 8))
sns.barplot(
    x="price", 
    y="product_category_name_english", 
    data=top_category_revenue, 
    palette="viridis", # Kembali ke warna awal
    ax=ax
)
ax.set_xlabel("Total Revenue", fontsize=15)
ax.set_ylabel(None)
st.pyplot(fig)

# --- BAGIAN 2: DISTRIBUSI REVIEW (Visualisasi Awal) ---
st.divider()
st.subheader("Review Score Distribution")
review_counts = main_df['review_score'].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(x=review_counts.index, y=review_counts.values, palette="crest", ax=ax)
ax.set_xlabel("Rating Score")
ax.set_ylabel("Number of Orders")
st.pyplot(fig)

# --- BAGIAN 3: ANALISIS LANJUTAN (RFM & Tabel) ---
st.divider()
st.subheader("Best Customer Based on RFM Parameters")

# Hitung RFM
recent_date = main_df['order_purchase_timestamp'].max()
rfm_df = main_df.groupby(by="customer_id", as_index=False).agg({
    "order_purchase_timestamp": "max",
    "order_id": "nunique",
    "price": "sum"
})
rfm_df.columns = ["customer_id", "max_order_timestamp", "frequency", "monetary"]
rfm_df["recency"] = rfm_df["max_order_timestamp"].apply(lambda x: (recent_date - x).days)
rfm_df.drop("max_order_timestamp", axis=1, inplace=True)

# Visualisasi RFM (Warna awal)
fig, ax = plt.subplots(nrows=1, ncols=3, figsize=(35, 15))
colors_rfm = ["#72BCD4", "#72BCD4", "#72BCD4", "#72BCD4", "#72BCD4"] # Warna biru awal

sns.barplot(y="recency", x="customer_id", data=rfm_df.sort_values(by="recency", ascending=True).head(5), palette=colors_rfm, ax=ax[0])
ax[0].set_title("By Recency (days)", fontsize=30)
ax[0].tick_params(axis='x', rotation=45, labelsize=20)

sns.barplot(y="frequency", x="customer_id", data=rfm_df.sort_values(by="frequency", ascending=False).head(5), palette=colors_rfm, ax=ax[1])
ax[1].set_title("By Frequency", fontsize=30)
ax[1].tick_params(axis='x', rotation=45, labelsize=20)

sns.barplot(y="monetary", x="customer_id", data=rfm_df.sort_values(by="monetary", ascending=False).head(5), palette=colors_rfm, ax=ax[2])
ax[2].set_title("By Monetary", fontsize=30)
ax[2].tick_params(axis='x', rotation=45, labelsize=20)

st.pyplot(fig)

# Tabel Detail
st.write("#### Detailed RFM Data (Top 10 Customers)")
st.dataframe(rfm_df.sort_values(by="monetary", ascending=False).head(10), use_container_width=True)

st.caption(f'Copyright (c) Nabillah Indah Tsuraya - 2026')