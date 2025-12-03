# 🎬 Video AI Search System

AI-powered search system that answers questions about Creative Commons and video licensing using 20 YouTube videos (618 chunks).

## 🚀 Quick Start

### Run Locally:
```bash
pip install -r requirements.txt
python simple_web_interface.py
```

Then open: `http://127.0.0.1:7860`

## 📦 What's Included

- **simple_web_interface.py** - Web UI (Gradio)
- **video_rag_system.py** - AI search engine
- **requirements.txt** - Dependencies
- **all_videos_chunked/** - 618 text chunks from 20 videos
- **video_embeddings/** - AI embeddings for semantic search
- **joblib_data/** - Processed dataset
- **search_system/** - Search index and metadata
- **pandas_dataset/** - Structured data

## 💡 Example Questions

- "How do I find Creative Commons videos on YouTube?"
- "Can I make money from Creative Commons content?"
- "How do I give credit to creators?"
- "What are the rules for using CC videos?"

## 🎯 Features

✅ Semantic search across 20 videos  
✅ 618 searchable chunks (~43 hours of content)  
✅ <100ms search speed  
✅ 60-79% accuracy  
✅ Video sources with timestamps  
✅ Multi-language support (English, Hindi)  

## 🔧 System Requirements

- Python 3.8+
- 2GB RAM minimum
- ~500MB disk space

## 📊 Performance

- **Search Speed:** <100ms per query
- **Accuracy:** 60-79% relevance match
- **Data Size:** 618 chunks from 20 videos
- **Model:** all-MiniLM-L6-v2

## 🌐 Deploy

### Hugging Face Spaces (Recommended):
1. Create Space at https://huggingface.co/spaces
2. Choose "Gradio" SDK
3. Upload all files from this folder
4. Done! Your AI is live

### Other Options:
- Render.com
- Railway.app
- Google Colab

## 📝 License

Creative Commons content from YouTube videos.

## 🎉 Ready to Use!

Your AI is fully functional and ready to answer questions about Creative Commons licensing!
