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

---

## 🔧 Engineering Notes & Fixes Applied

- **Hardware Optimization:** Switched from `gemma3:12b` to the quantized `gemma3:4b` model (`3.4 GB`) to run smoothly on consumer GPU/VRAM constraints (4 GB VRAM).
- **Dark-Mode Text Contrast Fix:** Added explicit CSS text colors (`#111827` / `#374151`) for headings and enforced white (`#ffffff`) text/caret styling inside the `stChatInput` textarea so input remains legible in Streamlit dark mode.
- **Language-Mixing Mitigation:** Smaller local models can occasionally mix languages or add transliterations on short prompts (e.g., `"hi"`). Implemented a Unicode regex `detect_language()` helper to deterministically inject the target output language into each request alongside strict negative constraints in the system prompt.
- **Low-Temperature Inference:** Configured `temperature: 0.2`, `num_ctx: 4096`, and `num_predict: 256` for concise, accurate, and deterministic responses.

---

## 👤 Author

**Tharusha Ariyarathna**  
- GitHub: [@tharusha0010](https://github.com/tharusha0010)