# 🤖 Multilingual Offline AI Chatbot

An offline, privacy-preserving multilingual AI assistant supporting **English**, **Sinhala**, and **Tamil**. Built with **Streamlit** and **Ollama** (`gemma3:4b`), this application performs local LLM inference directly on your machine without relying on external cloud APIs or internet connectivity.

---

## ✨ Features

- **100% Offline Inference:** Runs locally via Ollama, ensuring data privacy and zero API costs.
- **Multilingual Support:** Understands and responds in **English**, **Sinhala**, and **Tamil**.
- **Deterministic Language Routing:** Uses Unicode script regex detection (`detect_language()`) to reliably identify Sinhala (`U+0D80–U+0DFF`), Tamil (`U+0B80–U+0BFF`), and English inputs before prompting the model.
- **Strict Script Adherence:** Prevents language mixing, Romanized transliterations (e.g., Singlish), and unwanted bracketed translations.
- **Session Memory:** Maintains multi-turn conversation history using `st.session_state.messages`, with a one-click **Clear Chat** button in the sidebar.
- **Cross-Theme UI:** Styled with custom chat bubbles and explicit color rules for clean readability in both light and dark Streamlit themes.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Web UI:** Streamlit
- **Local LLM Runtime:** Ollama (`ollama` Python client)
- **Model:** `gemma3:4b` (3.4 GB quantized local model)
- **Version Control:** Git & GitHub

---

## 📁 Project Structure

```text
multilingual-offline-chatbot/
├── multilingual_chatbot.py   # Main Streamlit application & Ollama integration
├── requirements.txt          # Python dependencies
├── .gitignore                # Excludes local virtual environment (kdu_env/) and cache files
└── README.md                 # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

1. **Python 3.10+** installed on your system.
2. **Ollama** installed and running locally ([ollama.com](https://ollama.com/)).
3. Pull the `gemma3:4b` model via terminal:
   ```powershell
   ollama pull gemma3:4b
   ```
   Verify the model is available:
   ```powershell
   ollama list
   ```

### Installation & Setup (Windows PowerShell)

1. **Clone the repository:**
   ```powershell
   git clone [https://github.com/tharusha0010/multilingual-offline-chatbot.git](https://github.com/tharusha0010/multilingual-offline-chatbot.git)
   cd multilingual-offline-chatbot
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv kdu_env
   .\kdu_env\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

### Running the Application

```powershell
streamlit run multilingual_chatbot.py
```

The app will open automatically in your default browser at `http://localhost:8501`.

---

## 🧪 Sample Test Queries

| Language | Sample Prompt |
| :--- | :--- |
| **English** | `What is the capital of Sri Lanka?` |
| **Sinhala** | `ශ්‍රී ලංකාවේ අගනුවර කුමක්ද?` |
| **Tamil** | `இலங்கையின் தலைநகரம் எது?` |
<img width="915" height="887" alt="Screenshot 2026-12-24 220714" src="https://github.com/user-attachments/assets/926759a6-c8d8-45c6-81a6-b8c249ab2603" />

---

## 👤 Author

**Tharusha Ariyarathna**  
- GitHub: [@tharusha0010](https://github.com/tharusha0010)
