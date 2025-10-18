"""
Vectorizer for embedding-based similarity
Optional: Uses sentence-transformers if available
"""

import numpy as np
from typing import List, Tuple
import re


class SimpleVectorizer:
    """
    Simple TF-IDF-like vectorizer without external dependencies.
    Can be upgraded to use sentence-transformers later.
    """
    
    def __init__(self):
        self.vocabulary = {}
        self.idf_scores = {}
        self.is_fitted = False
    
    def tokenize(self, text: str) -> List[str]:
        """Simple tokenization"""
        text = text.lower()
        tokens = re.findall(r'\b\w+\b', text)
        return tokens
    
    def fit(self, documents: List[str]):
        """
        Fit the vectorizer on a corpus of documents.
        
        Args:
            documents (List[str]): List of text documents
        """
        # Build vocabulary
        all_tokens = set()
        for doc in documents:
            tokens = self.tokenize(doc)
            all_tokens.update(tokens)
        
        self.vocabulary = {token: idx for idx, token in enumerate(sorted(all_tokens))}
        
        # Calculate IDF scores
        doc_count = len(documents)
        token_doc_count = {token: 0 for token in self.vocabulary}
        
        for doc in documents:
            unique_tokens = set(self.tokenize(doc))
            for token in unique_tokens:
                if token in token_doc_count:
                    token_doc_count[token] += 1
        
        for token, count in token_doc_count.items():
            self.idf_scores[token] = np.log(doc_count / (1 + count))
        
        self.is_fitted = True
    
    def transform(self, text: str) -> np.ndarray:
        """
        Transform text into a vector.
        
        Args:
            text (str): Input text
            
        Returns:
            numpy array vector representation
        """
        if not self.is_fitted:
            raise ValueError("Vectorizer must be fitted before transform")
        
        tokens = self.tokenize(text)
        vector = np.zeros(len(self.vocabulary))
        
        # Count term frequencies
        token_counts = {}
        for token in tokens:
            token_counts[token] = token_counts.get(token, 0) + 1
        
        # Calculate TF-IDF
        for token, count in token_counts.items():
            if token in self.vocabulary:
                idx = self.vocabulary[token]
                tf = count / len(tokens) if tokens else 0
                idf = self.idf_scores.get(token, 0)
                vector[idx] = tf * idf
        
        # Normalize
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm
        
        return vector
    
    def fit_transform(self, documents: List[str]) -> List[np.ndarray]:
        """Fit and transform in one step"""
        self.fit(documents)
        return [self.transform(doc) for doc in documents]


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two vectors.
    
    Args:
        vec1, vec2: numpy arrays
        
    Returns:
        Similarity score between 0 and 1
    """
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return float(dot_product / (norm1 * norm2))


def find_similar_prompts(query: str, prompt_library: List[str], 
                         top_k: int = 5) -> List[Tuple[str, float]]:
    """
    Find similar prompts from a library using vectorization.
    
    Args:
        query (str): Query prompt
        prompt_library (List[str]): Library of prompts to search
        top_k (int): Number of similar prompts to return
        
    Returns:
        List of (prompt, similarity_score) tuples
    """
    if not prompt_library:
        return []
    
    vectorizer = SimpleVectorizer()
    
    # Fit on all prompts including query
    all_prompts = [query] + prompt_library
    vectorizer.fit(all_prompts)
    
    # Transform
    query_vec = vectorizer.transform(query)
    library_vecs = [vectorizer.transform(p) for p in prompt_library]
    
    # Calculate similarities
    similarities = []
    for i, lib_vec in enumerate(library_vecs):
        sim = cosine_similarity(query_vec, lib_vec)
        similarities.append((prompt_library[i], sim))
    
    # Sort and return top_k
    similarities.sort(key=lambda x: x[1], reverse=True)
    return similarities[:top_k]


class SemanticSearch:
    """
    Semantic search engine for prompts.
    Can be upgraded to use sentence-transformers or OpenAI embeddings.
    """
    
    def __init__(self):
        self.vectorizer = SimpleVectorizer()
        self.prompt_vectors = []
        self.prompts = []
    
    def add_prompts(self, prompts: List[str]):
        """Add prompts to the search index"""
        self.prompts.extend(prompts)
        
        # Re-fit vectorizer
        if self.prompts:
            self.vectorizer.fit(self.prompts)
            self.prompt_vectors = [
                self.vectorizer.transform(p) for p in self.prompts
            ]
    
    def search(self, query: str, top_k: int = 5) -> List[Tuple[str, float]]:
        """Search for similar prompts"""
        if not self.prompts:
            return []
        
        query_vec = self.vectorizer.transform(query)
        
        similarities = []
        for i, prompt_vec in enumerate(self.prompt_vectors):
            sim = cosine_similarity(query_vec, prompt_vec)
            similarities.append((self.prompts[i], sim))
        
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]
    
    def clear(self):
        """Clear the search index"""
        self.prompts = []
        self.prompt_vectors = []


# Try to import sentence-transformers if available
try:
    from sentence_transformers import SentenceTransformer
    
    class AdvancedVectorizer:
        """
        Advanced vectorizer using sentence-transformers.
        Falls back to SimpleVectorizer if not available.
        """
        
        def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
            self.model = SentenceTransformer(model_name)
        
        def encode(self, text: str) -> np.ndarray:
            """Encode text into embedding"""
            return self.model.encode(text, convert_to_numpy=True)
        
        def encode_batch(self, texts: List[str]) -> List[np.ndarray]:
            """Encode multiple texts"""
            return self.model.encode(texts, convert_to_numpy=True)
    
    ADVANCED_AVAILABLE = True

except ImportError:
    ADVANCED_AVAILABLE = False
    AdvancedVectorizer = None


def get_vectorizer(use_advanced: bool = False):
    """
    Factory function to get appropriate vectorizer.
    
    Args:
        use_advanced (bool): Try to use advanced vectorizer if available
        
    Returns:
        Vectorizer instance
    """
    if use_advanced and ADVANCED_AVAILABLE:
        try:
            return AdvancedVectorizer()
        except Exception:
            print("Warning: Could not load advanced vectorizer, using simple version")
            return SimpleVectorizer()
    
    return SimpleVectorizer()
