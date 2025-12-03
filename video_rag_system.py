
import joblib
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import os

os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['USE_TF'] = 'NO'

class VideoRAGSystem:
    def __init__(self):
        """Initialize the RAG system"""
        print("Loading RAG system...")
        self.df = joblib.load("joblib_data/video_dataset_with_embeddings.joblib")
        self.embeddings = np.load("search_system/embeddings.npy")
        self.model = SentenceTransformer('all-MiniLM-L6-v2', device='cpu')
        print(f"✓ Ready with {len(self.df)} video chunks")
    
    def search(self, query, top_k=5):
        """Search for relevant video chunks"""
        query_embedding = self.model.encode([query], convert_to_numpy=True)
        similarities = cosine_similarity(query_embedding, self.embeddings)[0]
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            results.append({
                'video': self.df.iloc[idx]['video_filename'],
                'start_time': self.df.iloc[idx]['start_time'],
                'end_time': self.df.iloc[idx]['end_time'],
                'text': self.df.iloc[idx]['text'],
                'language': self.df.iloc[idx]['language'],
                'similarity': float(similarities[idx])
            })
        return results
    
    def create_prompt(self, query, top_k=5):
        """Create RAG prompt with context"""
        results = self.search(query, top_k)
        
        context = "\n".join([
            f"[Source {i+1}] {r['video']} ({r['start_time']:.1f}s-{r['end_time']:.1f}s): {r['text']}"
            for i, r in enumerate(results)
        ])
        
        prompt = f"""Context from video library:
{context}

Question: {query}

Answer based on the context above:"""
        
        return prompt, results

# Usage example:
if __name__ == "__main__":
    rag = VideoRAGSystem()
    
    query = "How do I use Creative Commons videos?"
    prompt, results = rag.create_prompt(query, top_k=3)
    
    print("\nPrompt for LLM:")
    print(prompt)
    
    print("\nTop results:")
    for i, r in enumerate(results, 1):
        print(f"{i}. [{r['similarity']:.3f}] {r['text'][:80]}...")
