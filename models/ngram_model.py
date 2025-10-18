"""
N-gram model for text generation and prompt improvement
Simple statistical model without heavy ML dependencies
"""

import re
import random
from collections import defaultdict, Counter
from typing import List, Dict, Tuple


class NGramModel:
    """
    Simple N-gram language model for prompt generation and completion.
    """
    
    def __init__(self, n: int = 2):
        """
        Initialize N-gram model.
        
        Args:
            n (int): N-gram size (2 for bigrams, 3 for trigrams, etc.)
        """
        self.n = n
        self.ngrams = defaultdict(Counter)
        self.vocabulary = set()
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        text = text.lower()
        tokens = re.findall(r'\b\w+\b|[.,!?;]', text)
        return tokens
    
    def train(self, documents: List[str]):
        """
        Train the n-gram model on a corpus.
        
        Args:
            documents (List[str]): List of training documents
        """
        for doc in documents:
            tokens = ['<START>'] * (self.n - 1) + self.tokenize(doc) + ['<END>']
            self.vocabulary.update(tokens)
            
            # Build n-grams
            for i in range(len(tokens) - self.n + 1):
                context = tuple(tokens[i:i + self.n - 1])
                next_word = tokens[i + self.n - 1]
                self.ngrams[context][next_word] += 1
    
    def predict_next(self, context: Tuple[str, ...], top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Predict the next word given a context.
        
        Args:
            context (Tuple): Context words
            top_k (int): Number of predictions to return
            
        Returns:
            List of (word, probability) tuples
        """
        if context not in self.ngrams:
            return []
        
        word_counts = self.ngrams[context]
        total = sum(word_counts.values())
        
        predictions = [
            (word, count / total) 
            for word, count in word_counts.items()
        ]
        
        predictions.sort(key=lambda x: x[1], reverse=True)
        return predictions[:top_k]
    
    def generate(self, seed: str = None, max_length: int = 20) -> str:
        """
        Generate text using the n-gram model.
        
        Args:
            seed (str): Starting text (optional)
            max_length (int): Maximum number of words to generate
            
        Returns:
            Generated text
        """
        if seed:
            tokens = self.tokenize(seed)
            context = tuple(tokens[-(self.n - 1):])
        else:
            context = tuple(['<START>'] * (self.n - 1))
        
        generated = list(context) if seed else []
        
        for _ in range(max_length):
            predictions = self.predict_next(context)
            
            if not predictions or predictions[0][0] == '<END>':
                break
            
            # Sample next word (weighted by probability)
            words, probs = zip(*predictions)
            next_word = random.choices(words, weights=probs)[0]
            
            if next_word == '<END>':
                break
            
            generated.append(next_word)
            context = tuple(list(context)[1:] + [next_word])
        
        # Clean up and return
        result = ' '.join(generated)
        result = result.replace(' ,', ',').replace(' .', '.')
        result = result.replace(' !', '!').replace(' ?', '?')
        return result
    
    def suggest_improvements(self, prompt: str, num_suggestions: int = 3) -> List[str]:
        """
        Suggest improvements to a prompt using the n-gram model.
        
        Args:
            prompt (str): Original prompt
            num_suggestions (int): Number of suggestions to return
            
        Returns:
            List of improved prompt suggestions
        """
        suggestions = []
        tokens = self.tokenize(prompt)
        
        # Try completing the prompt
        for _ in range(num_suggestions):
            context = tuple(tokens[-(self.n - 1):])
            continuation = self.generate(seed=' '.join(tokens), max_length=10)
            
            if continuation != prompt:
                suggestions.append(continuation)
        
        return suggestions


class PromptExpander:
    """
    Expands prompts using learned patterns from examples.
    """
    
    def __init__(self):
        self.patterns = defaultdict(list)
        self.common_additions = {
            "image": [
                "in high resolution",
                "with detailed textures",
                "photorealistic style",
                "dramatic lighting",
                "cinematic composition"
            ],
            "text": [
                "with clear structure",
                "in an engaging style",
                "with vivid descriptions",
                "using concrete examples",
                "maintaining consistent tone"
            ],
            "code": [
                "with proper error handling",
                "following best practices",
                "with clear documentation",
                "optimized for performance",
                "with unit tests"
            ]
        }
    
    def learn_from_examples(self, examples: List[Dict[str, str]]):
        """
        Learn expansion patterns from example prompt pairs.
        
        Args:
            examples (List[Dict]): List of {"original": "...", "improved": "..."}
        """
        for example in examples:
            original = example.get("original", "")
            improved = example.get("improved", "")
            
            if not original or not improved:
                continue
            
            # Extract the addition
            if improved.startswith(original):
                addition = improved[len(original):].strip()
                if addition:
                    # Categorize by type
                    prompt_type = self._detect_type(original)
                    self.patterns[prompt_type].append(addition)
    
    def _detect_type(self, text: str) -> str:
        """Detect the type of prompt"""
        text_lower = text.lower()
        
        if any(word in text_lower for word in ["image", "photo", "picture", "render"]):
            return "image"
        elif any(word in text_lower for word in ["code", "function", "script", "program"]):
            return "code"
        elif any(word in text_lower for word in ["write", "story", "essay", "article"]):
            return "text"
        
        return "general"
    
    def expand(self, prompt: str, num_additions: int = 2) -> str:
        """
        Expand a prompt with learned or common additions.
        
        Args:
            prompt (str): Original prompt
            num_additions (int): Number of additions to include
            
        Returns:
            Expanded prompt
        """
        prompt_type = self._detect_type(prompt)
        
        # Try to use learned patterns first
        available_additions = self.patterns.get(prompt_type, [])
        
        # Fall back to common additions
        if not available_additions:
            available_additions = self.common_additions.get(prompt_type, [])
        
        if not available_additions:
            return prompt
        
        # Select random additions
        num_additions = min(num_additions, len(available_additions))
        selected = random.sample(available_additions, num_additions)
        
        expanded = prompt.rstrip('.!?') + ", " + ", ".join(selected)
        
        return expanded


def load_example_prompts(file_path: str = "models/examples.json") -> List[Dict[str, str]]:
    """
    Load example prompts from JSON file.
    
    Args:
        file_path (str): Path to examples file
        
    Returns:
        List of example prompt dictionaries
    """
    import json
    import os
    
    if not os.path.exists(file_path):
        return []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Warning: Could not load examples from {file_path}: {e}")
        return []


def create_default_model() -> NGramModel:
    """
    Creates a default n-gram model trained on common prompt patterns.
    
    Returns:
        Trained NGramModel
    """
    default_prompts = [
        "Create a detailed image of a sunset over mountains",
        "Generate a professional photograph of a modern building",
        "Write a story about a space adventure",
        "Develop a Python function for data processing",
        "Design a logo with minimalist style",
        "Create realistic render of futuristic car",
        "Write formal business report about market trends",
        "Generate code with error handling and documentation"
    ]
    
    model = NGramModel(n=2)
    model.train(default_prompts)
    
    return model
