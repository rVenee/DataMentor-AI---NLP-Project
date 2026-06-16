# 🧠 DataMentor AI: ML Pipeline Consultant

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama_Llama_3-White?style=for-the-badge&logo=meta&logoColor=black)

**DataMentor AI** adalah sebuah asisten cerdas berbasis Multi-Agent workflow yang dirancang untuk membantu memecahkan masalah dalam alur kerja Data Science dan Machine Learning. Dibangun secara lokal menggunakan Llama 3 via Ollama, proyek ini menjamin 100% privasi data pengguna tanpa memerlukan koneksi ke API pihak ketiga.

Proyek ini dikembangkan sebagai UAS Praktikum **Natural Language Processing (NLP)** – Program Studi Teknik Informatika, Universitas Islam Riau.

---

## ✨ Fitur Utama

* **Multi-Agent Routing (LangGraph):** Menggunakan arsitektur conditional edge untuk mendeteksi niat pengguna dan mendistribusikan tugas kepada agen yang spesifik:
    * 📊 **Data Wrangler Agent:** Spesialis dalam Exploratory Data Analysis (EDA) dan teknik pembersihan data (missing values, outliers).
    * 🧠 **Model Architect Agent:** Spesialis dalam pemilihan algoritma machine learning dan penentuan metrik evaluasi.
* **Privacy-First & Local LLM:** Berjalan secara offline di mesin lokal menggunakan **Ollama (Llama 3)**, memastikan dataset atau deskripsi masalah yang sensitif (seperti data medis atau finansial) tidak pernah bocor ke internet.
* **Live Workflow Monitor:** Antarmuka web dilengkapi dengan indikator stepper dinamis yang memvisualisasikan jalur pengambilan keputusan (routing) agen secara real-time.
* **Modern UI:** Antarmuka dengan design dashboard analitik gelap yang profesional, interaktif, dan mendukung rendering format Markdown.

## 📸 Screenshot Antarmuka

**Tampilan Utama Sistem (Kondisi Awal)**<br>
<img src="assets/DataMentorAI.png" alt="Tampilan Utama" width="850"/>

<br>

**Proses Analisis & Hasil Laporan**
| Tampilan Input & Monitor Agent | Hasil Laporan Analisis AI |
| :---: | :---: |
| <img src="assets/ss_input.png" alt="Tampilan Input" width="400"/> | <img src="assets/ss_output.png" alt="Tampilan Output" width="400"/> |

---

## 🚀 Cara Menjalankan Program

Ikuti langkah-langkah di bawah ini untuk menguji dan menjalankan **DataMentor AI** di komputer lokal.

### 1. Persyaratan Sistem
* **Python 3.8** atau yang lebih baru.
* **Ollama** dengan model Llama 3 terinstal.

### 2. Instalasi Ollama & Llama 3 Lokal
Jika belum memiliki Ollama, unduh dan instal melalui situs resmi [ollama.com](https://ollama.com/). Setelah terinstal, buka terminal/CMD dan unduh model Llama 3 dengan perintah:
```bash
ollama run llama3
```
Pastikan aplikasi Ollama tetap berjalan di latar belakang komputermu selama program ini digunakan (berjalan di port `11434`).

### 3. Setup Virtual Environment
Buka terminal, arahkan ke folder proyek ini, dan buat virtual environment agar pustaka yang diinstal tidak mengganggu sistem Python utama:
```bash
# Membuat virtual environment
python -m venv env

# Mengaktifkan virtual environment
env\Scripts\activate
```

### 4. Instalasi Library (Dependencies)
Setelah virtual environment aktif (ditandai dengan munculnya `(env)` di terminal), instal seluruh pustaka yang diperlukan:
```bash
pip install fastapi uvicorn pydantic langchain-ollama langgraph python-dotenv
```

### 5. Konfigurasi Environment Variables (LangSmith)
Aplikasi ini terhubung dengan LangSmith untuk keperluan tracing arsitektur LangGraph. Buat file bernama `.env` di dalam folder utama proyek, lalu isi dengan konfigurasi berikut:
```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_ENDPOINT="https://api.smith.langchain.com"
LANGCHAIN_API_KEY="masukkan_api_key_langsmith_milikmu"
LANGCHAIN_PROJECT="UAS_Prak_NLP_DataMentorAI"
```
* (Catatan: Pastikan nama project di atas sesuai dengan yang ingin kamu pantau di dashboard LangSmith).

### 6. Menjalankan Server FastAPI
Jalankan server aplikasi melalui terminal:
```bash
python main.py
```
Tunggu hingga terminal mengonfirmasi bahwa server Uvicorn telah menyala. Buka *web browser* dan akses alamat berikut untuk mulai berinteraksi dengan AI:

**`http://localhost:8000`**