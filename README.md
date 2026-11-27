# 🤖 SurveySentry: Advanced Google Form Automation

[![Python](https://img.shields.io/badge/Python-3.14-blue.svg)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4.x-green.svg)](https://www.selenium.dev/)
[![Status](https://img.shields.io/badge/Status-Stable-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)]()

> **The "Smart" way to generate dataset.**  
> Bukan sekadar bot spammer. Ini adalah *Statistical Data Generator* berbasis algoritma Selenium yang dirancang untuk kebutuhan riset akademis dan simulasi perilaku manusia.

---

## 🌟 Mengapa Project Ini Dibuat?

Masalah utama dalam *survey fabrication* konvensional adalah **Pola Robot (Straight-lining)** dan **Multikolinearitas Sempurna** yang menyebabkan data ditolak saat uji statistik (SPSS/SmartPLS/Amos).

**SurveySentry** hadir dengan pendekatan **"Persona Injection"**:
1.  **Persona-Based Logic**: Bot membagi responden ke dalam peran psikologis (Contoh: "The Skeptic", "The Eco-Conscious", "The Random").
2.  **Anti-Multicollinearity**: Menggunakan rasio distribusi (70:20:10) untuk memastikan variansi data cukup untuk regresi linier, namun tetap menjaga signifikansi hipotesis.
3.  **Human-Like Interaction**: Jeda waktu acak (Random sleep), scroll behavior, dan handling error otomatis.

---

## 🚀 Fitur Utama

### 🧠 1. Persona Mixer Engine (70/20/10 Rule)
Script tidak mengisi secara acak buta. Script menggunakan distribusi probabilitas:
*   **70% Target Persona**: Menjawab sesuai hipotesis yang diinginkan (misal: "Orang kaya yang tidak peduli lingkungan").
*   **20% Contrast Persona**: Menjawab sebaliknya (untuk validitas diskriminan statistik).
*   **10% Noise/Random**: Simulasi *human error* agar data terlihat organik.

### 🎯 2. Weighted Demographic Bias
Kita bisa mengatur **Populasi Sampel** sesuai target riset:
*   **Universitas**: 62% UMN, 38% Atma Jaya (Configurable).
*   **Angkatan**: Dominan Maba (2025) untuk simulasi tren terbaru.
*   **Spending Power**: Bias ke Menengah-Atas (untuk riset perilaku konsumtif).

### 🛡️ 3. Robust Error Recovery
*   **Auto-Restart**: Jika browser crash atau internet putus, bot otomatis reload dan lanjut dari nomor terakhir.
*   **Grid Question Handling**: Mendeteksi dan menjawab soal "Kisi-kisi" yang kompleks secara akurat.
*   **Required Field Validation**: Memastikan tidak ada soal wajib yang terlewat sebelum submit.

---

## 🛠️ Instalasi & Penggunaan

### Prerequisite
*   Google Chrome Terbaru
*   Python 3.x

### 1. Clone Repository
```bash
git clone https://github.com/username/survey-sentry.git
cd survey-sentry
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi
Buka `bot.py` dan atur URL form serta target respons:
```python
FORM_URL = "https://forms.gle/..."
TOTAL_RESPONSES = 183
```

### 4. Jalankan Bot
```bash
python bot.py
```
*Duduk manis, dan biarkan AI bekerja.*

---

## 📊 Logic Breakdown (Under The Hood)

Snippet logika bagaimana bot menentukan sikap (Attitude) berdasarkan Persona:

```python
# Contoh Logika di 'bot.py'
if persona == "TARGET": 
    # Skenario: Mahasiswa Kaya tapi Skeptis
    if q_type == "bad_habit": target_score_type = "high" # Sering beli plastik
    elif q_type == "knowledge": target_score_type = "low" # Kurang edukasi
    
elif persona == "CONTRAST":
    # Skenario: Mahasiswa Aktivis Lingkungan
    if q_type == "bad_habit": target_score_type = "low" # Jarang beli plastik
    elif q_type == "knowledge": target_score_type = "high" # Paham isu
```

---

## 📜 Disclaimer
Project ini dibuat untuk tujuan **Edukasi & Eksperimen Data Engineering**. Penggunaan untuk memanipulasi data publik atau merugikan pihak lain ditanggung sepenuhnya oleh pengguna.

---
*Created with ❤️ by Data Engineering Team.*
