import streamlit as st
import pandas as pd

st.set_page_config(page_title="Rekomendasi Mata Kuliah", page_icon="💀", layout="centered")
st.title("💀 Rekomendasi Mata Kuliah Semester Berikutnya (Wajib + Pilihan)💀")

MAX_SKS = 24  # Maksimum SKS per semester

# -------- DATA MATA KULIAH --------
data_makul = [
    [1,"Bahasa Inggris",2,"Wajib"],[1,"Pancasila",2,"Wajib"],[1,"Bahasa Indonesia",2,"Wajib"],
    [1,"Basic Science",3,"Wajib"],[1,"Pengenalan Teknologi Informasi",2,"Wajib"],
    [1,"Pengantar Matematika Modern",0,"Wajib"],[1,"Matematika Diskret 1",0,"Wajib"],[1,"Kalkulus",0,"Wajib"],
    [2,"Agama",2,"Wajib"],[2,"Kewarganegaraan",2,"Wajib"],[2,"Literasi Digital",2,"Wajib"],
    [2,"Kalkulus Integral",4,"Wajib"],[2,"Aljabar Linear Elementer",3,"Wajib"],
    [2,"Matematika Diskret 2",2,"Wajib"],[2,"Metode Statistika",3,"Wajib"],
    [3,"Geometri",3,"Wajib"],[3,"Kalkulus Multivariable",3,"Wajib"],[3,"Algoritma dan Pemrograman",3,"Wajib"],
    [3,"Pengantar Aljabar Abstrak 1",3,"Wajib"],[3,"Pemrograman Linear",3,"Wajib"],[3,"Teori Peluang",3,"Wajib"],
    [3,"Analisis Regresi",3,"Pilihan"],[3,"Statistik Non Parametrik",2,"Pilihan"],
    [3,"Teori Bilangan",2,"Pilihan"],[3,"Teori Graf Lanjut",2,"Pilihan"],[3,"Analisis Vektor",2,"Pilihan"],
    [4,"Persamaan Diferensial Biasa",3,"Wajib"],[4,"Pengantar Aljabar Abstrak 2",3,"Wajib"],
    [4,"Aljabar Linear",3,"Wajib"],[4,"Pengantar Statistika Matematika",3,"Wajib"],[4,"Riset Operasi",2,"Wajib"],
    [4,"Pengantar Analisis Numerik",3,"Wajib"],
    [4,"Geometri Transformasi",2,"Pilihan"],[4,"Teori Grup Hingga",2,"Pilihan"],
    [4,"Analisis Multivariat",3,"Pilihan"],[4,"Metode Sampling",4,"Pilihan"],[4,"Logika Fuzzy",3,"Pilihan"],
    [4,"Teori Permainan",2,"Pilihan"],[4,"Piranti Lunak Matematika",2,"Pilihan"],[4,"Kreativitas Matematika",2,"Pilihan"],
    [5,"Pengantar Analisis Real 1",3,"Wajib"],[5,"Persamaan Diferensial Parsial",3,"Wajib"],
    [5,"Fungsi Variabel Kompleks 1",3,"Wajib"],[5,"Pengantar Proses Stokastik",3,"Wajib"],
    [5,"Pemodelan Matematika",3,"Wajib"],
    [5,"Aplikasi Aljabar Linear",2,"Pilihan"],[5,"Aljabar Linear Numerik",3,"Pilihan"],[5,"Sistem Dinamik",3,"Pilihan"],
    [5,"Pengantar Teori Optimasi",3,"Pilihan"],[5,"Metode Numerik",2,"Pilihan"],[5,"Rancangan Percobaan",3,"Pilihan"],
    [5,"Analisis Data",3,"Pilihan"],[5,"Rivalitas Matematika",2,"Pilihan"],
    [6,"Pengantar Analisis Real 2",3,"Wajib"],[6,"Fungsi Variabel Kompleks 2",3,"Wajib"],
    [6,"Teknik Penulisan Ilmiah",2,"Wajib"],[6,"Tugas Khusus",2,"Wajib"],[6,"Karir dalam Matematika",1,"Wajib"],
    [6,"Kalimantan Barat dalam Matematika",3,"Wajib"],
    [6,"Teori Koding",3,"Pilihan"],[6,"Pengantar Ruang Metrik",2,"Pilihan"],[6,"Pengantar Topologi",2,"Pilihan"],
    [6,"Masalah Syarat Batas",3,"Pilihan"],[6,"Riset Operasi Lanjut",2,"Pilihan"],
    [6,"Pengantar Mekanika Fluida",3,"Pilihan"],[6,"Metode Deret Waktu",3,"Pilihan"],
    [6,"Pengantar Matematika Keuangan",2,"Pilihan"],[6,"Persamaan Diferensial Numerik",3,"Pilihan"],
    [7,"Seminar",2,"Wajib"],[7,"KKM/KP",2,"Wajib"],
    [7,"Pengantar Matematika Aktuaria",3,"Pilihan"],[7,"Kapita Selekta Statistika",2,"Pilihan"],
    [7,"Pengantar Analisis Fungsional",2,"Pilihan"],[7,"Kapita Selekta Matematika",2,"Pilihan"],
    [7,"Pengantar Metode Element Hingga",3,"Pilihan"]
]

df_makul = pd.DataFrame(data_makul, columns=["Semester","Nama Mata Kuliah","SKS","Jenis"])

# --- Pilih semester ---
semester_input = st.selectbox("Pilih semester input", sorted(df_makul["Semester"].unique()))
df_wajib_input = df_makul[(df_makul["Semester"]==semester_input) & (df_makul["Jenis"]=="Wajib")]

# --- Input nilai ---
st.write(f"### Masukkan nilai mata kuliah wajib semester {semester_input}")
nilai_input = {}
for idx, row in df_wajib_input.iterrows():
    nilai_input[row["Nama Mata Kuliah"]] = st.number_input(
        f"{row['Nama Mata Kuliah']} ({row['SKS']} SKS)", min_value=0.0, max_value=4.0, step=0.1
    )

# --- Tombol Hitung ---
if st.button("Hitung Rekomendasi Semester Berikutnya"):
    avg_nilai = sum(nilai_input.values())/len(nilai_input)

    if avg_nilai >= 3.5: kategori = "Mudah"
    elif avg_nilai >= 3.0: kategori = "Sedang"
    else: kategori = "Sulit"

    semester_next = semester_input + 1
    df_next = df_makul[df_makul["Semester"]==semester_next]

    # --- Deteksi mata kuliah yang harus diulang ---
    mata_kuliah_ulang = [mk for mk, nilai in nilai_input.items() if nilai <= 1.0]

    # --- Rekomendasi semester berikutnya ---
    wajib_next = df_next[df_next["Jenis"]=="Wajib"]
    total_wajib_sks = wajib_next["SKS"].sum()
    sisa_sks = MAX_SKS - total_wajib_sks

    pilihan_next = df_next[df_next["Jenis"]=="Pilihan"].copy()
    pilihan_next = pilihan_next.sort_values(by="SKS", ascending=(kategori!="Mudah"))

    pilihan_rekom = []
    sks_terpakai = 0
    for idx, row in pilihan_next.iterrows():
        if sks_terpakai + row["SKS"] <= sisa_sks:
            pilihan_rekom.append(f"{row['Nama Mata Kuliah']} ({row['SKS']} SKS)")
            sks_terpakai += row["SKS"]

    # --- OUTPUT ---
    st.write("### ☠️ Mata Kuliah Wajib Semester Berikutnya")
    for idx, row in wajib_next.iterrows():
        st.write(f"- {row['Nama Mata Kuliah']} ({row['SKS']} SKS)")

    st.write(f"### ☠️ Rekomendasi Mata Kuliah Pilihan ({sks_terpakai} SKS)")
    for m in pilihan_rekom:
        st.write(f"- {m}")

    # --- Peringatan mengulang ---
    if mata_kuliah_ulang:
        st.warning("⚠️ Mata kuliah yang harus diulang di semester berikutnya:")
        for mk in mata_kuliah_ulang:
            st.warning(f"- {mk} (nilai ≤ 1.0)")

    st.success(f"Kategori kemampuan kamu: **{kategori}**")
