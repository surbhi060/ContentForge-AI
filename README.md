# ContentForge AI 🚀
### Prompt-Powered Content Generator

ContentForge AI is a Python-based terminal application powered by Google's Gemini API. It generates creative, platform-specific social media captions based on user-provided topics and preferences.

## ✨ Features

- **AI-Powered Generation:** Generates multiple caption options using Google Gemini.
- **Multi-Platform Support:** Instagram, LinkedIn and X.
- **Customizable Tone:** Creative, Professional, Casual and Humorous.
- **Caption Length:** Short, Medium and Long.
- **Audience Targeting:** Students, Recruiters, Developers, Entrepreneurs and General Audience.
- **Spelling Correction:** Automatically corrects input topics.
- **Content Suggestions:** Provides alternative angles, hooks and calls to action.
- **Generation History:** Maintains a record of generated content.
- **Save Captions:** Stores selected captions locally.
- **Clipboard Support:** Copies generated content.
- **Error Handling:** Handles API and connection errors gracefully.
- **Secure API Key Management:** Uses environment variables to protect API credentials.

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- JSON

## 📁 Project Structure

```text
ContentForge/
│
├── main.py
├── prompt.py
├── test_api.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env (create locally)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ContentForge
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Get a Gemini API key from Google AI Studio:

https://aistudio.google.com/

Create a `.env` file in the project root and add:

```env
GEMINI_API_KEY=your_api_key_here
```

Never share or commit your actual API key.

### 5. Run ContentForge

```bash
python main.py
```

## 💻 How It Works

1. Enter a topic for content generation.
2. Select your preferred social media platform.
3. Choose a content tone.
4. Select caption length.
5. Select your target audience.
6. ContentForge generates caption options and additional suggestions.
7. Save or copy your preferred content.

## 🔐 Security

- API credentials are stored in a local `.env` file.
- Environment variables are loaded using `python-dotenv`.
- Sensitive files and local virtual environments are excluded through `.gitignore`.

## 🎯 Project Objective

The objective of ContentForge is to explore practical Large Language Model integration, prompt engineering, API communication and building AI-powered applications using Python.

## 👩‍💻 Author

**Surbhi Choudhari**

Generative AI Engineering Intern — SkillMe

---

*Built as part of the SkillMe Generative AI Engineering Internship — Week 1 Project.*