# 🏥 MedVitals AI

**MedVitals AI** is a multimodal AI-powered medical assistant built with **Python and Streamlit**. It allows users to interact with an AI assistant using text, images, videos, and voice.

The project uses AI models through **OpenRouter** to generate educational health-related responses and provides features such as AI analysis, voice responses, PDF reports, and chat history.

> ⚠️ **Disclaimer:** MedVitals AI is an educational project and is not a replacement for a qualified medical professional. AI-generated information may be inaccurate. Always consult a healthcare professional for medical concerns.

---

## ✨ Features

* 💬 **Symptom Analysis** — Describe symptoms and receive an AI-generated educational response.
* 🖼️ **Medical Image Analysis** — Upload supported medical images for AI-assisted analysis.
* 🎥 **Video Analysis** — Upload a medical video and analyze selected extracted frames.
* 🎤 **Voice Input** — Record your voice and convert speech into text.
* 🔊 **AI Voice Response** — Convert AI-generated responses into audio.
* 📄 **PDF Medical Report** — Generate downloadable reports from AI analysis.
* 💬 **Chat History** — Store previous conversations locally.
* 🤖 **AI Summary** — Generate a structured summary from available inputs.
* 📊 **Risk Indicator** — Provides a basic educational risk indication based on entered symptoms.
* 🌐 **Streamlit Interface** — Simple and interactive web-based UI.

---

## 🧠 AI Workflow

```text
                 ┌──────────────────┐
                 │   User Input     │
                 └────────┬─────────┘
                          │
         ┌────────────────┼────────────────┐
         │                │                │
         ▼                ▼                ▼
      💬 Text          🖼️ Image          🎥 Video
         │                │                │
         ▼                ▼                ▼
     Text AI          Vision AI      Frame Extraction
         │                │                │
         └────────────────┼────────────────┘
                          │
                          ▼
                 🤖 AI Response
                          │
              ┌───────────┼───────────┐
              ▼           ▼           ▼
           🔊 Audio      📄 PDF     💬 History
```

### 🏗️ System Architecture

The following diagram illustrates the high-level architecture of MedVitals AI and how its different components interact.

```mermaid
flowchart TB
    U(["👤 User"])

    subgraph INPUT["Multimodal Input Layer"]
        A["💬 Text Input"]
        B["🖼️ Image Upload"]
        C["🎥 Video Upload"]
        D["🎤 Voice Input"]
    end

    subgraph APP["Application Layer"]
        E["🐍 Python"]
        F["🌐 Streamlit UI"]
        G["Input Processing"]
    end

    subgraph AI["AI Processing Layer"]
        H["OpenRouter API"]
        I["Text AI Models"]
        J["Vision AI Models"]
    end

    subgraph OUTPUT["Output Layer"]
        K["🤖 AI Response"]
        L["🔊 Voice Response"]
        M["📄 PDF Report"]
        N["💬 Chat History"]
    end

    U --> F
    A --> G
    B --> G
    C --> G
    D --> G

    F --> E
    E --> G
    G --> H
    H --> I
    H --> J
    I --> K
    J --> K

    K --> L
    K --> M
    K --> N

    style U fill:#312E81,color:#fff
    style F fill:#6D28D9,color:#fff
    style H fill:#4338CA,color:#fff
    style K fill:#7C3AED,color:#fff
```

### 🔄 Multimodal Processing Workflow

```mermaid
flowchart TD
    A(["Start"]) --> B["Receive User Input"]

    B --> C{"Input Type"}

    C -->|Text| D["Process Text"]
    C -->|Image| E["Process Image"]
    C -->|Video| F["Extract Selected Frames"]
    C -->|Voice| G["Speech-to-Text"]

    D --> H["AI Processing"]
    E --> H
    F --> H
    G --> H

    H --> I["OpenRouter API"]
    I --> J["Generate AI Response"]
    J --> K["Display Response"]

    K --> L["Optional Output Generation"]
    L --> M["Audio Response"]
    L --> N["PDF Report"]
    L --> O["Save Chat History"]

    style A fill:#312E81,color:#fff
    style I fill:#6D28D9,color:#fff
    style J fill:#4338CA,color:#fff
    style K fill:#7C3AED,color:#fff
```

---

## 🛠️ Tech Stack

### Programming

* Python

### Frontend / UI

* Streamlit
* HTML/CSS through Streamlit components

### AI

* OpenRouter API
* OpenAI Python SDK
* Qwen-based AI models
* Vision-capable AI models

### Computer Vision

* OpenCV
* Pillow
* Base64 image encoding

### Voice

* Speech-to-Text
* gTTS (Google Text-to-Speech)

### PDF

* ReportLab

### Data / Storage

* JSON
* Local file storage

---

## 📂 Project Structure

```text
Medical_AI_Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── utils/
│   ├── ai.py
│   ├── vision.py
│   ├── video.py
│   ├── speech.py
│   ├── voice_input.py
│   ├── pdf_report.py
│   ├── history.py
│   └── __init__.py
│
├── outputs/
│   ├── audio/
│   ├── frames/
│   └── reports/
│
└── assets/
```

> **Security:** `.env` should remain local and must never be committed to GitHub.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/arish096/MedVitals.AI
cd Medical_AI_Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv medenv
```

### 3. Activate the environment

**Windows:**

```bash
medenv\Scripts\activate
```

**macOS / Linux:**

```bash
source medenv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never upload `.env` to GitHub.

Add this to `.gitignore`:

```gitignore
.env
.env.*
medenv/
venv/
__pycache__/
*.pyc
outputs/
```

---

## ▶️ Run the Application

Start Streamlit:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🖼️ Supported Inputs

| Input | Feature |
|---|---|
| 💬 Text | Symptom Analysis |
| 🖼️ JPG / JPEG / PNG | Image Analysis |
| 🎥 MP4 / MOV / AVI | Video Analysis |
| 🎤 Voice | Speech-to-Text |
| 🔊 AI Response | Text-to-Speech |

---

## 📄 Generated Outputs

MedVitals AI can generate:

* AI health analysis
* Voice responses
* PDF reports
* Extracted video frames
* Local chat history

### 📊 Output Generation Workflow

```mermaid
flowchart LR
    A["🤖 AI Analysis"] --> B["Structured Response"]

    B --> C["🔊 Text-to-Speech"]
    B --> D["📄 PDF Generation"]
    B --> E["💬 Chat History"]

    C --> F["Audio Output"]
    D --> G["Downloadable Report"]
    E --> H["Saved Conversations"]

    style A fill:#312E81,color:#fff
    style B fill:#4338CA,color:#fff
    style F fill:#6D28D9,color:#fff
    style G fill:#7C3AED,color:#fff
```

---

## 🔐 Security

This project uses environment variables for API credentials.

**Never commit:**

```text
.env
API keys
Access tokens
Passwords
Private credentials
```

If an API key is accidentally pushed to a public repository, revoke it immediately and generate a new one.

---

## 🚀 Future Improvements

Planned improvements include:

* 🌍 Multi-language support
* 🧪 Medical PDF / blood report analysis
* 💊 Prescription OCR
* 🧠 RAG-based medical document Q&A
* 🤖 More advanced agentic workflows
* 📊 Health dashboard
* 🗄️ Database integration
* 🔐 User authentication
* ☁️ Cloud deployment
* 📱 Mobile-friendly interface
* 🏥 Healthcare resource integration

---

## 🎯 Learning Objectives

This project demonstrates practical experience with:

* AI API integration
* Prompt engineering
* Multimodal AI workflows
* Computer vision
* Speech processing
* Video frame extraction
* PDF generation
* Streamlit application development
* Python modular programming
* Environment variable management
* API error handling
* Local data persistence

---

## ⚠️ Medical Disclaimer

MedVitals AI is an **educational AI project**.

It does not provide professional medical diagnosis, treatment, or emergency medical services. AI-generated results can be incomplete or incorrect.

For medical concerns, diagnosis, treatment decisions, or emergencies, consult an appropriately qualified healthcare professional.

---

## 👨‍💻 Author

**Arish Islam**

Built as an AI/ML and multimodal application project using Python, Streamlit, OpenRouter, computer vision, and speech technologies.

---

## ⭐ If You Like This Project

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

[![GitHub](https://img.shields.io/badge/GitHub-MedVitals.AI-181717?style=for-the-badge&logo=github)](https://github.com/arish096/MedVitals.AI)

<div align="center">

### 🏥 MedVitals AI

**Multimodal AI. Smarter Interaction. Educational Health Insights.**

**Built with ❤️ by Arish Islam**

</div>
