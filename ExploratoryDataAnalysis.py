import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Memuat data penjualan
# Pastikan file CSV berada di folder yang sama dengan script python ini
df = pd.read_csv('data_penjualan_swalayan.csv')

# 2. Menampilkan ringkasan statistik data
print("--- Ringkasan Informasi Data ---")
print(df.info())
print("\n--- Ringkasan Statistik Deskriptif ---")
print(df.describe())

# Mengatur tema visualisasi
sns.set_theme(style="whitegrid")

# 3 & 4. Membuat visualisasi & Menganalisis distribusi/hubungan variabel

# Visualisasi 1: Histogram jumlah
plt.figure(figsize=(8, 5))
sns.histplot(df['jumlah'], bins=10, kde=True, color='skyblue')
plt.title('1. Distribusi Jumlah Penjualan (Quantity)')
plt.xlabel('Jumlah Barang Terjual')
plt.ylabel('Frekuensi')
plt.tight_layout()
plt.savefig('1_Histogram_Jumlah.png')
plt.show()

# Visualisasi 2: Histogram harga satuan
plt.figure(figsize=(8, 5))
sns.histplot(df['harga_satuan'], bins=10, kde=True, color='lightgreen')
plt.title('2. Distribusi Harga Satuan')
plt.xlabel('Harga Satuan (Rp)')
plt.ylabel('Frekuensi')
plt.tight_layout()
plt.savefig('2_Histogram_Harga.png')
plt.show()

# Visualisasi 3: Scatter plot jumlah vs total penjualan
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='jumlah', y='total_harga', hue='nama_produk', s=100, palette='Set2')
plt.title('3. Hubungan Jumlah vs Total Penjualan')
plt.xlabel('Jumlah Barang')
plt.ylabel('Total Penjualan (Rp)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('3_Scatter_Plot.png')
plt.show()

# Visualisasi 4: Bar chart produk terlaris
plt.figure(figsize=(10, 6))
# Agregasi untuk mencari produk paling laris berdasarkan kuantitas
produk_terlaris = df.groupby('nama_produk')['jumlah'].sum().sort_values(ascending=False).reset_index()

sns.barplot(data=produk_terlaris, x='nama_produk', y='jumlah', palette='viridis')
plt.title('4. Produk Terlaris Berdasarkan Total Jumlah Terjual')
plt.xlabel('Nama Produk')
plt.ylabel('Total Kuantitas Terjual')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('4_Bar_Chart_Produk.png')
plt.show()

# Identifikasi temuan (Output Konsol)
print("\n--- Top 3 Produk Terlaris ---")
print(produk_terlaris.head(3))
