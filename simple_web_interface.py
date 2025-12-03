"""
Simple Web Interface for Your Video RAG System
Run this to see your AI in a browser!
"""

try:
    import gradio as gr
    GRADIO_AVAILABLE = True
except ImportError:
    GRADIO_AVAILABLE = False

from video_rag_system import VideoRAGSystem
import os

os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['USE_TF'] = 'NO'

if not GRADIO_AVAILABLE:
    print("=" * 70)
    print("📦 Installing Gradio for web interface...")
    print("=" * 70)
    import subprocess
    subprocess.run(["pip", "install", "gradio"], check=True)
    import gradio as gr

print("=" * 70)
print("🚀 Starting Your Video AI Web Interface...")
print("=" * 70)

# Initialize your AI
print("\n🤖 Loading AI system...")
rag = VideoRAGSystem()
print("✅ AI Ready!\n")

def search_videos(question, num_results=3):
    """Search function for the web interface"""
    if not question.strip():
        return "Please enter a question!"
    
    results = rag.search(question, top_k=num_results)
    
    # Format results nicely
    output = f"🔍 **Question:** {question}\n\n"
    output += f"📊 **Found {len(results)} relevant answers:**\n\n"
    output += "─" * 70 + "\n\n"
    
    for i, r in enumerate(results, 1):
        output += f"### Result {i} (Relevance: {r['similarity']:.1%})\n\n"
        output += f"**🎥 Video:** {r['video']}\n\n"
        output += f"**⏱️ Timestamp:** {r['start_time']:.1f}s - {r['end_time']:.1f}s\n\n"
        output += f"**🌍 Language:** {r['language']}\n\n"
        output += f"**💬 Content:**\n> {r['text']}\n\n"
        output += "─" * 70 + "\n\n"
    
    return output

# Create the web interface
with gr.Blocks(title="Video AI Search") as demo:
    gr.Markdown("""
    # 🎬 Your Video AI System
    ### Ask questions about Creative Commons and video licensing!
    
    Your AI has knowledge from 20 videos (618 chunks, ~43 hours of content)
    """)
    
    with gr.Row():
        with gr.Column():
            question_input = gr.Textbox(
                label="Ask Your Question",
                placeholder="e.g., How do I use Creative Commons videos?",
                lines=2
            )
            num_results = gr.Slider(
                minimum=1,
                maximum=10,
                value=3,
                step=1,
                label="Number of Results"
            )
            search_btn = gr.Button("🔍 Search", variant="primary", size="lg")
        
    with gr.Row():
        output = gr.Markdown(label="Results")
    
    # Example questions
    gr.Markdown("### 💡 Try these example questions:")
    with gr.Row():
        gr.Examples(
            examples=[
                ["How do I find Creative Commons videos on YouTube?"],
                ["Can I use Creative Commons content commercially?"],
                ["How do I give credit to creators?"],
                ["Can I edit and remix Creative Commons videos?"],
                ["What are the rules for using CC videos?"]
            ],
            inputs=question_input
        )
    
    # Connect the button
    search_btn.click(
        fn=search_videos,
        inputs=[question_input, num_results],
        outputs=output
    )
    
    gr.Markdown("""
    ---
    ### 📊 System Stats
    - **Videos**: 20
    - **Chunks**: 618
    - **Languages**: English, Hindi
    - **Search Speed**: <100ms
    - **Status**: ✅ Online
    """)

print("=" * 70)
print("🌐 WEB INTERFACE STARTING...")
print("=" * 70)
print("\n📍 Your AI will open in your browser!")
print("💡 If it doesn't open automatically, copy the URL shown below\n")

# Launch the interface
demo.launch(
    share=False,
    server_name="127.0.0.1",
    server_port=7860,
    show_error=True
)
