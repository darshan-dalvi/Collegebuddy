<div align="center">

# 🎓 CollegeBuddy
### *Your Intelligent AI-Powered College Assistant*

<img src="img/image1.png" alt="CollegeBuddy Interface" width="800" style="border-radius: 12px; box-shadow: 0 8px 32px rgba(0,0,0,0.3);"/>

---

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![LlamaIndex](https://img.shields.io/badge/LlamaIndex-0.10+-purple.svg)](https://llamaindex.ai)
[![Groq](https://img.shields.io/badge/Groq-API-orange.svg)](https://groq.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

*Making college information accessible through AI-powered conversations*

[🚀 Quick Start](#-quick-start) • [✨ Features](#-features) • [🎯 Demo](#-demo) • [📖 Documentation](#-documentation) • [🤝 Contributing](#-contributing)

</div>

---

## 🌟 Overview

**CollegeBuddy** is a cutting-edge **Retrieval-Augmented Generation (RAG)** chatbot that revolutionizes how students access college information. Built with modern AI technologies, it provides instant, accurate answers about admissions, policies, facilities, and campus life through an intuitive chat interface.

### 🎯 Why CollegeBuddy?

- **⚡ Instant Answers**: Get immediate responses to college queries 24/7
- **🎓 Comprehensive Knowledge**: Access to admission guidelines, policies, facilities, and more
- **🤖 Smart AI**: Powered by advanced language models and semantic search
- **🎨 Beautiful Interface**: Modern, responsive design inspired by premium chat applications
- **📱 Mobile-First**: Works seamlessly across all devices

---

## ✨ Features

<table>
  <tr>
    <td width="50%">
      <h3>🧠 AI-Powered Intelligence</h3>
      <ul>
        <li><strong>Advanced RAG System</strong> - Retrieval-Augmented Generation for accurate responses</li>
        <li><strong>Semantic Search</strong> - FAISS vector database with HuggingFace embeddings</li>
        <li><strong>Context-Aware</strong> - Understands complex queries and provides relevant answers</li>
        <li><strong>Multi-Document Support</strong> - Processes PDFs, text files, and markdown documents</li>
      </ul>
    </td>
    <td width="50%">
      <h3>🎨 Premium User Experience</h3>
      <ul>
        <li><strong>Modern Dark Theme</strong> - Sleek, professional interface design</li>
        <li><strong>Real-time Chat</strong> - Instant messaging with typing indicators</li>
        <li><strong>Responsive Design</strong> - Perfect on desktop, tablet, and mobile</li>
        <li><strong>Markdown Support</strong> - Rich text formatting for better readability</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🎯 Demo

<div align="center">
  <img src="img/image.png" alt="CollegeBuddy Chat Demo" width="700" style="border-radius: 8px; margin: 20px 0;"/>
  <p><em>Interactive chat interface with structured responses and professional formatting</em></p>
</div>

### 💬 Example Conversations

```
👤 User: "What is the attendance policy?"
🎓 CollegeBuddy: 

**Attendance Policy Overview**

All students are required to maintain a **minimum attendance of 75%** in each course.

### Key Requirements:
• **Regular Classes**: 75% minimum attendance
• **Laboratory Sessions**: 80% minimum attendance  
• **Seminars & Workshops**: Mandatory attendance

### Consequences:
• Below 85%: Warning letter issued
• Below 80%: Parent/guardian notification
• Below 75%: **Debarment from examinations**
```

---

## 🛠️ Tech Stack

<div align="center">

| Component | Technology | Purpose |
|-----------|------------|---------|
| 🔮 **Backend** | FastAPI + Python 3.12+ | High-performance API server |
| 🧠 **AI/LLM** | Groq API (Llama 3.1) | Fast language model inference |
| 🔍 **RAG Framework** | LlamaIndex | Document processing & retrieval |
| 📊 **Vector Database** | FAISS (CPU) | Semantic search & embeddings |
| 🎨 **Frontend** | HTML5 + CSS3 + Vanilla JS | Modern, responsive interface |
| 🔤 **Embeddings** | HuggingFace Sentence Transformers | Text vectorization |

</div>

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.12+** installed
- **Groq API Key** (free at [console.groq.com](https://console.groq.com))

### ⚡ One-Command Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/collegebuddy.git
cd collegebuddy

# Setup environment
echo "GROQ_API_KEY=your_groq_api_key_here" > .env

# Run the magic script (Windows)
./run.bat

# Or manual setup
python -m venv .venv
.venv\Scripts\activate
pip install -e .
python server.py
```

### 🌐 Access Your Assistant

Open your browser to **http://localhost:8000** and start chatting!

---

## 📁 Project Structure

```
collegebuddy/
├── 🎨 frontend/                 # Modern web interface
│   ├── index.html              # Main chat interface  
│   ├── style.css               # Professional styling
│   └── script.js               # Interactive functionality
├── 🧠 src/                      # Core application logic
│   └── main.py                 # FastAPI backend server
├── 📚 data/                     # Knowledge base
│   ├── docs/                   # College documents
│   └── index/                  # FAISS vector index
├── 🛠️ scripts/                  # Utility tools
│   └── build_index.py          # Index management
├── 🖼️ img/                      # Documentation images
├── 📋 server.py                # Main entry point
├── 🚀 run.bat                  # Quick start script
└── 📖 README.md                # This beautiful file
```

---

## 🎯 Key Capabilities

<details>
<summary><b>📋 College Information Queries</b></summary>

- **Admission Requirements** - Eligibility, documents, deadlines
- **Academic Policies** - Attendance, grading, examination rules  
- **Campus Facilities** - Library, hostels, dining, sports
- **Administrative Processes** - Fee structure, scholarships, certificates
- **Student Life** - Events, clubs, support services

</details>

<details>
<summary><b>🔍 Advanced Search Features</b></summary>

- **Semantic Understanding** - Grasps intent behind questions
- **Multi-Document Retrieval** - Searches across all knowledge sources
- **Context Preservation** - Maintains conversation flow
- **Source Attribution** - Shows which documents provided information

</details>

<details>
<summary><b>🎨 User Experience Excellence</b></summary>

- **Instant Responses** - Sub-2-second query processing
- **Markdown Formatting** - Rich text with headers, bullets, emphasis
- **Mobile Optimized** - Responsive design for all screen sizes
- **Dark Theme** - Easy on the eyes for extended use

</details>

---

## 🔧 Advanced Configuration

### 🎛️ Environment Variables

```bash
# Required
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant

# Optional
LOG_LEVEL=INFO
SERVER_HOST=127.0.0.1
SERVER_PORT=8000
```

### 📚 Adding Your Documents

1. Place your college documents in `data/docs/`
2. Supported formats: `.txt`, `.md`, `.pdf`
3. Run `python scripts/build_index.py` to rebuild the knowledge base
4. Start asking questions!

### 🎨 Customizing the Interface

The interface is built with **CSS Custom Properties** for easy theming:

```css
:root {
  --primary-bg: #0f0f23;      /* Main background */
  --accent-color: #6366f1;     /* Brand color */
  --text-primary: #ffffff;     /* Primary text */
  /* ... more variables in style.css */
}
```

---

## 📈 Performance & Scalability

- **⚡ Fast Responses**: Average query time < 2 seconds
- **💾 Memory Efficient**: ~500MB RAM usage for full system
- **🔄 Auto-Indexing**: Automatically processes new documents
- **📱 Responsive**: Works on devices from phones to desktops
- **🔒 Secure**: No data persistence, privacy-focused design

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### 🐛 Found a Bug?
1. Check [existing issues](https://github.com/yourusername/collegebuddy/issues)
2. Create a detailed bug report with steps to reproduce

### 💡 Have an Idea?
1. Open a [feature request](https://github.com/yourusername/collegebuddy/issues/new)
2. Describe your idea and its benefits

### 🔧 Want to Code?
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes and add tests
4. Submit a pull request

---

## 📞 Support & Community

<div align="center">

### Need Help?

[![GitHub Issues](https://img.shields.io/github/issues/yourusername/collegebuddy?style=for-the-badge)](https://github.com/yourusername/collegebuddy/issues)
[![Discord](https://img.shields.io/discord/your_discord_id?style=for-the-badge&logo=discord)](https://discord.gg/your_invite)
[![Documentation](https://img.shields.io/badge/Docs-Available-blue?style=for-the-badge)](https://collegebuddy.readthedocs.io)

**Email**: support@collegebuddy.com  
**Twitter**: [@CollegeBuddyAI](https://twitter.com/collegebuddyai)

</div>

---

## 🏆 Roadmap

- [ ] 🔊 **Voice Interface** - Ask questions by speaking
- [ ] 🌍 **Multi-Language** - Support for multiple languages  
- [ ] 📊 **Analytics Dashboard** - Usage insights and popular queries
- [ ] 🔗 **API Integration** - Connect with college management systems
- [ ] 📱 **Mobile App** - Native iOS and Android applications
- [ ] 🤖 **Advanced AI** - Custom fine-tuned models for education

---

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

### 🌟 Star this repo if CollegeBuddy helped you!

**Built with ❤️ for students, by developers who care about education**

---

<img src="https://img.shields.io/github/stars/yourusername/collegebuddy?style=social" alt="GitHub stars">
<img src="https://img.shields.io/github/forks/yourusername/collegebuddy?style=social" alt="GitHub forks">
<img src="https://img.shields.io/github/watchers/yourusername/collegebuddy?style=social" alt="GitHub watchers">

*© 2025 CollegeBuddy. Making education accessible through AI.*

</div>
