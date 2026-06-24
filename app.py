import streamlit as st
from openai import OpenAI

# Konfigurasi halaman
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 Simple AI Chatbot")

# Sidebar untuk memilih model dan API key
with st.sidebar:
    st.header("Konfigurasi")
    api_key = st.text_input("API Key", type="password")
    model = st.selectbox(
        "Pilih Model",
        ["gpt-3.5-turbo", "gpt-4", "deepseek-chat", "gemini-pro"]
    )
    base_url = st.text_input("Base URL (opsional)", 
                             placeholder="https://api.deepseek.com/v1")
    st.markdown("---")
    st.caption("Gunakan API key dari penyedia pilihan Anda.")

# Inisialisasi riwayat chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Tampilkan riwayat chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input pengguna
if prompt := st.chat_input("Ketik pesan Anda..."):
    if not api_key:
        st.error("Masukkan API key di sidebar terlebih dahulu.")
        st.stop()

    # Tambahkan pesan user ke riwayat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Siapkan client OpenAI (kompatibel dengan endpoint lain)
    client = OpenAI(
        api_key=api_key,
        base_url=base_url if base_url else "https://api.openai.com/v1"
    )

    # Panggil API
    with st.chat_message("assistant"):
        with st.spinner("Berpikir..."):
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=st.session_state.messages,
                    stream=True
                )
                # Tampilkan respons secara streaming
                full_response = ""
                placeholder = st.empty()
                for chunk in response:
                    if chunk.choices[0].delta.content:
                        full_response += chunk.choices[0].delta.content
                        placeholder.markdown(full_response + "▌")
                placeholder.markdown(full_response)
                st.session_state.messages.append(
                    {"role": "assistant", "content": full_response}
                )
            except Exception as e:
                st.error(f"Error: {e}")