# 🤖 Chatur — AI Chatbot (Desktop App)

Chatur is a desktop AI chatbot built with **Python** and **Tkinter**, powered by the **Google Gemini API**. It features a login/signup authentication system, dark/light mode, and a responsive chat interface. This project demonstrates GUI development, API integration, and user-focused design.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)
![Gemini API](https://img.shields.io/badge/AI-Gemini%20API-4285F4?logo=google)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

---

## 🚀 Features

* 🔐 Login & Signup system (file-based authentication)
* 💬 AI-powered chatbot using the Gemini API
* 🌙 Dark / Light mode toggle
* 🖼️ Custom logo and robot avatar support
* 🧠 Smart chatbot behavior via system instructions
* 📜 Scrollable chat interface
* ⚡ Auto dependency installation

---

## 🛠️ Tech Stack

| Component        | Technology              |
|-------------------|--------------------------|
| Language          | Python 3.9+              |
| GUI               | Tkinter                  |
| Image Handling    | Pillow                   |
| AI Backend        | google-generativeai (Gemini API) |

---

## 📦 Installation

### 1. Clone the repository
```bash
git clone https://github.com/bhushancodes07/chatur-chatbot.git
cd chatur-chatbot
```

### 2. (Recommended) Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
> If `requirements.txt` isn't present yet, install manually:
> ```bash
> pip install google-generativeai pillow
> ```

### 4. Run the app
```bash
python final_version.py
```

---

## 🔑 API Setup

**Never hardcode or upload your real API key to GitHub.** Use an environment variable instead:

1. Get your API key from [Google AI Studio](https://aistudio.google.com/).
2. Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
3. Load it in your code:
   ```python
   import os
   from dotenv import load_dotenv

   load_dotenv()
   genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
   ```
4. Add `.env` to your `.gitignore` (already included in this repo).

---

## 🖼️ Image Setup

Ensure these image files are present in the project folder before running the app:

* `chatur_logo.png`
* `robot_face.png`

---

## 📂 Project Structure

```
chatur-chatbot/
 ├── final_version.py       # Main application file
 ├── chatur_logo.png         # App logo
 ├── robot_face.png          # Chatbot avatar
 ├── requirements.txt        # Python dependencies
 ├── .env                     # API key (not committed)
 ├── .gitignore
 └── README.md
```

---

## 🧩 Troubleshooting

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| Blank/missing images | Confirm `chatur_logo.png` and `robot_face.png` are in the root folder |
| API errors | Double-check your API key and internet connection |
| Tkinter not found (Linux) | Run `sudo apt-get install python3-tk` |

---

## 🗺️ Roadmap

* [ ] Add voice input/output
* [ ] Persistent chat history
* [ ] Multi-user session support
* [ ] Package as a standalone `.exe` / `.app`

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes
4. Open a pull request

---

## 👨‍💻 Author

**Bhushan Baviskar** and **Legendary 4's**

* GitHub: [@bhushancodes07](https://github.com/bhushancodes07)
* Email: [bhushanbaviskar663@gmail.com](mailto:bhushanbaviskar663@gmail.com)

---

## 📜 License

This project is intended for **educational purposes**. Feel free to fork and build upon it, with credit to the original author.
