# 🤖 Simple AI Chatbot
Chatbot web interaktif berbasis Streamlit yang dapat terhubung dengan berbagai penyedia AI, seperti OpenAI, DeepSeek, Gemini, Ollama, dan layanan lain yang kompatibel dengan API OpenAI.

UI yang bersih, konfigurasi langsung dari sidebar, dan dukungan streaming membuat chatbot ini mudah digunakan dan dikustomisasi.

## Fitur

Dukungan multi-model AI melalui satu antarmuka

Respons real-time streaming (teks muncul secara bertahap)

Konfigurasi model dan API key langsung dari sidebar

Riwayat percakapan tersimpan selama sesi

Siap dijalankan secara lokal tanpa dependensi rumit

## Persyaratan
Python 3.8+

Koneksi internet (kecuali jika menggunakan Ollama lokal)

API key dari penyedia yang dipilih:

OpenAI

DeepSeek

Google AI Studio (untuk Gemini)

Ollama berjalan di lokal (opsional)

## Instalasi
### Clone repositori

git clone https://github.com/farizsidki/simple-ai-chatbot.git

cd simple-ai-chatbot

### (Opsional) Buat virtual environment

python -m venv venv
source venv/bin/activate (Linux/Mac)

venv\Scripts\activate (Windows)

### Install dependensi

pip install -r requirements.txt

## Konfigurasi
Semua pengaturan dilakukan melalui sidebar aplikasi (tidak perlu file .env).

Setelah menjalankan aplikasi, di sidebar Anda akan menemukan:

API Key : Masukkan API key penyedia Anda.

Pilih Model : Pilih model (daftar default tersedia, bisa diketik manual).

Base URL (opsional) : Untuk endpoint selain OpenAI, isi URL dasar API. Contoh:

DeepSeek: https://api.deepseek.com/v1

Ollama lokal: http://localhost:11434/v1

Gemini (via proxy/openai-compatible): sesuai konfigurasi

## Menjalankan Aplikasi
streamlit run app.py

Buka browser di alamat yang muncul (biasanya http://localhost:8501), lalu:

Isi API key di sidebar.

Pilih model (misal gpt-3.5-turbo, deepseek-chat, gemini-pro, llama3, dll).

Ketik pesan di kolom input dan nikmati percakapan.

## Penyedia yang Didukung
### 1. OpenAI
API Key: dari platform.openai.com/api-keys

Model: gpt-3.5-turbo, gpt-4, dll.

Base URL: biarkan kosong (default https://api.openai.com/v1)

### 2. DeepSeek
API Key: dari platform.deepseek.com/api_keys

Model: deepseek-chat, deepseek-coder

Base URL: https://api.deepseek.com/v1

### 3. Google Gemini
API Key: dari Google AI Studio

Model: gemini-pro, gemini-1.5-pro, dll.

Base URL: gunakan perantara OpenAI-compatible

### 4. Ollama (lokal)
API Key: bisa diisi string apa saja (tidak digunakan)

Model: nama model yang sudah di-pull, misal llama3, mistral

Base URL: http://localhost:11434/v1

Pastikan Ollama sudah berjalan dengan perintah "ollama serve"

## Struktur Proyek
simple-ai-chatbot/

├── app.py (Aplikasi utama Streamlit)

├── requirements.txt (Daftar dependensi Python)

└── README.md (Dokumentasi ini)

## Troubleshooting
Masalah: streamlit: command not found

Solusi: Pastikan sudah menginstal dengan "pip install streamlit" dan virtual environment aktif.

Masalah: Error API 401 Unauthorized

Solusi: Periksa kembali API key dan base URL. Pastikan API key valid dan memiliki kredit.

Masalah: Model tidak ditemukan

Solusi: Ketik manual nama model yang tepat sesuai penyedia.

Masalah: Streaming tidak muncul

Solusi: Coba nonaktifkan stream=True sementara di app.py untuk cek respons utuh.

## Kontribusi
Kontribusi sangat diterima! Silakan buka issue atau kirim pull request.

## Lisensi


## Penghargaan
Streamlit – framework UI Python yang luar biasa

OpenAI Python SDK – pustaka klien yang kompatibel luas

Selamat mencoba dan bereksperimen dengan AI chatbot Anda!
