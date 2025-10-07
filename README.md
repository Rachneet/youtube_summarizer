# 🎥 YouTube Summarizer

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)](https://langchain.com/)
[![Gradio](https://img.shields.io/badge/Gradio-5.49+-orange.svg)](https://gradio.app/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Transform any YouTube video into actionable insights with AI-powered summarization and intelligent Q&A capabilities.

## 🚀 Features

### 📝 **Smart Video Summarization**
- **Intelligent Content Extraction**: Automatically fetches YouTube video transcripts with language preference for English
- **AI-Powered Summarization**: Uses Meta's Llama 3.2-3B-Instruct model for generating concise, informative summaries
- **Context-Aware Processing**: Filters out timestamps and focuses on meaningful content

### 🔍 **Interactive Q&A System**
- **Semantic Search**: Advanced FAISS-based vector search for finding relevant video segments
- **Context-Aware Answers**: Retrieves and synthesizes information from multiple transcript chunks
- **Natural Language Processing**: Ask questions in plain English and get accurate, contextual responses

### 🎯 **User-Friendly Interface**
- **Web-Based GUI**: Clean, intuitive Gradio interface accessible from any browser
- **Real-Time Processing**: Instant transcript fetching and processing
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## 🏗️ Architecture

```
📦 YouTube Summarizer
├── 🎬 Video Processing     → Transcript extraction & preprocessing
├── 🧠 AI Models           → LLM integration (Llama 3.2) + Embeddings
├── 🔍 Vector Search       → FAISS indexing for semantic retrieval
├── 💬 Chain Operations    → LangChain for prompt management
└── 🌐 Web Interface       → Gradio-powered user interface
```

### Core Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| **`ytbot.py`** | Main orchestration logic | LangChain chains |
| **`process.py`** | YouTube transcript extraction | YouTube Transcript API |
| **`vectorize.py`** | Semantic search & retrieval | FAISS vector store |
| **`llm.py`** | AI model management | HuggingFace endpoints |
| **`prompts.py`** | Prompt engineering | LangChain templates |
| **`app.py`** | Web interface | Gradio |

## 🛠️ Installation

### Prerequisites
- Python 3.12 or higher
- HuggingFace API key (for AI models)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/Rachneet/youtube_summarizer.git
   cd youtube_summarizer
   ```

2. **Install dependencies**
   ```bash
   # Using uv (recommended)
   uv install

   # Or using pip
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Create a .env file
   echo "HUGGINGFACE_API_KEY=your_huggingface_api_key_here" > .env
   ```

4. **Launch the application**
   ```bash
   python app.py
   ```

5. **Access the interface**
   Open your browser and navigate to `http://localhost:7860`

## 📚 Usage

### Video Summarization

1. **Paste YouTube URL**: Enter any YouTube video URL in the input field
2. **Generate Summary**: Click "Summarize Video" to get an AI-generated summary
3. **Review Results**: Get a concise paragraph highlighting the video's main points

```python
# Example usage in code
from src.ytbot import summarize_video

summary = summarize_video("https://www.youtube.com/watch?v=example")
print(summary)
```

### Interactive Q&A

1. **Load Video**: Enter the same YouTube URL
2. **Ask Questions**: Type any question about the video content
3. **Get Answers**: Receive contextually relevant answers based on the transcript

```python
# Example usage in code
from src.ytbot import answer_question

answer = answer_question(
    "https://www.youtube.com/watch?v=example",
    "What are the main topics discussed?"
)
print(answer)
```

## 🔧 Configuration

### Model Selection

The application uses carefully selected models for optimal performance:

- **LLM**: `meta-llama/Llama-3.2-3B-Instruct` - Balances performance and speed
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` - Efficient semantic understanding

### Customization Options

```python
# Adjust chunk size for processing
chunk_size = 200  # Characters per chunk
chunk_overlap = 20  # Overlap between chunks

# Modify retrieval parameters
k = 7  # Number of relevant chunks to retrieve

# Model parameters
generation_params = {
    "max_new_tokens": 1024,
    "temperature": 0.1,
    "top_k": 50,
    "top_p": 0.95,
}
```

## 🎯 Use Cases

### 📚 **Educational Content**
- Summarize lecture videos for quick review
- Extract key concepts from educational YouTube channels
- Create study notes from video tutorials

### 📰 **News & Analysis**
- Get quick summaries of news videos
- Extract main points from political discussions
- Analyze documentary content

### 💼 **Professional Development**
- Summarize conference talks and webinars
- Extract insights from industry expert videos
- Create meeting notes from recorded sessions

### 🎮 **Content Creation**
- Research trending topics quickly
- Gather information from competitor analysis
- Extract quotes and key points for content planning

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes**: Implement your feature or fix
4. **Add tests**: Ensure your changes work correctly
5. **Commit changes**: `git commit -m 'Add amazing feature'`
6. **Push to branch**: `git push origin feature/amazing-feature`
7. **Open a Pull Request**: Describe your changes and submit for review

### Development Setup

```bash
# Install development dependencies
uv install --dev

# Run tests
pytest

# Format code
black src/
isort src/

# Type checking
mypy src/
```

## 📋 Requirements

### Core Dependencies
```
faiss-cpu>=1.12.0          # Vector similarity search
gradio>=5.49.0             # Web interface
langchain>=0.3.27          # LLM orchestration
langchain-community>=0.3.30 # Community integrations
langchain-groq>=0.3.8      # Groq integration
langchain-huggingface>=0.3.1 # HuggingFace integration
langchain-openai>=0.3.35   # OpenAI integration
streamlit>=1.50.0          # Alternative UI framework
youtube-transcript-api>=1.2.2 # YouTube transcript extraction
```

## 🚧 Roadmap

### Upcoming Features
- [ ] 🌍 **Multi-language Support**: Support for non-English videos
- [ ] 📊 **Analytics Dashboard**: Usage statistics and insights
- [ ] 💾 **Session Persistence**: Save and reload previous sessions
- [ ] 🔄 **Batch Processing**: Process multiple videos simultaneously
- [ ] 📱 **Mobile App**: Native mobile application
- [ ] 🎨 **Custom Themes**: Personalized UI themes
- [ ] 🔗 **API Endpoints**: RESTful API for integration

### Potential Integrations
- Integration with note-taking apps (Notion, Obsidian)
- Export capabilities (PDF, Markdown, JSON)
- Calendar integration for scheduled processing
- Slack/Discord bot functionality

## 🐛 Troubleshooting

### Common Issues

**Issue**: "No transcript available"
```
Solution: Some videos don't have transcripts or may be region-locked.
Try with a different video or check if the video has captions enabled.
```

**Issue**: HuggingFace API errors
```
Solution: Verify your API key is correctly set in the .env file.
Check your HuggingFace account for API usage limits.
```

**Issue**: Memory errors during processing
```
Solution: Try with shorter videos or adjust the chunk_size parameter
in the configuration to use smaller chunks.
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **[LangChain](https://langchain.com/)** - For the excellent LLM orchestration framework
- **[HuggingFace](https://huggingface.co/)** - For providing access to state-of-the-art AI models
- **[Gradio](https://gradio.app/)** - For the intuitive web interface framework
- **[FAISS](https://github.com/facebookresearch/faiss)** - For efficient similarity search
- **Meta AI** - For the Llama 3.2 language model

## 📞 Support

- 🐛 **Bug Reports**: [Open an issue](https://github.com/Rachneet/youtube_summarizer/issues)
- 💡 **Feature Requests**: [Start a discussion](https://github.com/Rachneet/youtube_summarizer/discussions)
- 📧 **Direct Contact**: [Email maintainer](mailto:your-email@example.com)

---

<div align="center">
  <p><strong>⭐ Star this repository if you find it helpful!</strong></p>
  <p>Made with ❤️ by <a href="https://github.com/Rachneet">Rachneet</a></p>
</div>