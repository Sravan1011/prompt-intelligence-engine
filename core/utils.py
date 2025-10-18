"""
Utility functions for the Prompt Intelligence Engine
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any
import re


def load_json(file_path: str) -> Dict:
    """
    Loads JSON data from a file.
    
    Args:
        file_path (str): Path to JSON file
        
    Returns:
        Dictionary with JSON data
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: {file_path} not found. Returning empty dict.")
        return {}
    except json.JSONDecodeError:
        print(f"Warning: {file_path} is not valid JSON. Returning empty dict.")
        return {}


def save_json(data: Dict, file_path: str) -> bool:
    """
    Saves data to a JSON file.
    
    Args:
        data (Dict): Data to save
        file_path (str): Path to save to
        
    Returns:
        True if successful
    """
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving JSON to {file_path}: {e}")
        return False


def log_interaction(prompt: str, refined_prompts: List[str], scores: List[float], 
                   analysis: Dict = None, log_dir: str = "data/logs") -> None:
    """
    Logs user interaction to a JSON file for future analysis.
    
    Args:
        prompt (str): Original prompt
        refined_prompts (List): List of refined prompts
        scores (List): Corresponding scores
        analysis (Dict): Prompt analysis
        log_dir (str): Directory to save logs
    """
    os.makedirs(log_dir, exist_ok=True)
    
    timestamp = datetime.now().isoformat()
    log_entry = {
        "timestamp": timestamp,
        "original_prompt": prompt,
        "analysis": analysis,
        "refined_variants": [
            {"prompt": rp, "score": score} 
            for rp, score in zip(refined_prompts, scores)
        ]
    }
    
    # Create filename with date
    date_str = datetime.now().strftime("%Y-%m-%d")
    log_file = os.path.join(log_dir, f"log_{date_str}.jsonl")
    
    # Append to JSONL file
    try:
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
    except Exception as e:
        print(f"Warning: Could not save log: {e}")


def clean_prompt(prompt: str) -> str:
    """
    Cleans and normalizes a prompt.
    
    Args:
        prompt (str): Raw prompt
        
    Returns:
        Cleaned prompt
    """
    # Remove extra whitespace
    prompt = ' '.join(prompt.split())
    
    # Remove multiple punctuation
    prompt = re.sub(r'([.!?])\1+', r'\1', prompt)
    
    # Capitalize first letter
    if prompt:
        prompt = prompt[0].upper() + prompt[1:]
    
    return prompt.strip()


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncates text to a maximum length.
    
    Args:
        text (str): Text to truncate
        max_length (int): Maximum length
        suffix (str): Suffix to add if truncated
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def format_score(score: float, style: str = "bar") -> str:
    """
    Formats a score for display.
    
    Args:
        score (float): Score between 0 and 1
        style (str): Display style ('bar', 'percentage', 'grade')
        
    Returns:
        Formatted score string
    """
    if style == "bar":
        bar_length = 20
        filled = int(score * bar_length)
        bar = "█" * filled + "░" * (bar_length - filled)
        return f"{bar} {score:.2f}"
    
    elif style == "percentage":
        return f"{score * 100:.1f}%"
    
    elif style == "grade":
        if score >= 0.9:
            return "A+"
        elif score >= 0.8:
            return "A"
        elif score >= 0.7:
            return "B"
        elif score >= 0.6:
            return "C"
        elif score >= 0.5:
            return "D"
        else:
            return "F"
    
    return f"{score:.2f}"


def extract_keywords(text: str, top_n: int = 5) -> List[str]:
    """
    Extracts key words from text (simple frequency-based).
    
    Args:
        text (str): Input text
        top_n (int): Number of keywords to return
        
    Returns:
        List of keywords
    """
    # Remove common stop words
    stop_words = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", 
                  "of", "with", "by", "from", "as", "is", "was", "are", "were", "be"}
    
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    words = [w for w in words if w not in stop_words]
    
    # Count frequency
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
    
    # Sort by frequency
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    
    return [word for word, freq in sorted_words[:top_n]]


def colorize_text(text: str, color: str = "default") -> str:
    """
    Adds ANSI color codes to text for terminal display.
    
    Args:
        text (str): Text to colorize
        color (str): Color name
        
    Returns:
        Colorized text
    """
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "magenta": "\033[95m",
        "cyan": "\033[96m",
        "white": "\033[97m",
        "bold": "\033[1m",
        "underline": "\033[4m",
        "default": "\033[0m"
    }
    
    reset = "\033[0m"
    color_code = colors.get(color, "")
    
    return f"{color_code}{text}{reset}"


def create_banner(text: str, width: int = 60, char: str = "=") -> str:
    """
    Creates a banner for text.
    
    Args:
        text (str): Text to display
        width (int): Banner width
        char (str): Border character
        
    Returns:
        Formatted banner
    """
    lines = [
        char * width,
        text.center(width),
        char * width
    ]
    return "\n".join(lines)


def validate_prompt(prompt: str, min_length: int = 3, max_length: int = 1000) -> tuple:
    """
    Validates a prompt for basic requirements.
    
    Args:
        prompt (str): Prompt to validate
        min_length (int): Minimum length
        max_length (int): Maximum length
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not prompt or not prompt.strip():
        return False, "Prompt cannot be empty"
    
    if len(prompt) < min_length:
        return False, f"Prompt too short (minimum {min_length} characters)"
    
    if len(prompt) > max_length:
        return False, f"Prompt too long (maximum {max_length} characters)"
    
    return True, "Valid"


def get_project_root() -> str:
    """
    Gets the project root directory.
    
    Returns:
        Path to project root
    """
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ensure_data_dirs() -> None:
    """
    Ensures all necessary data directories exist.
    """
    root = get_project_root()
    dirs = [
        os.path.join(root, "data"),
        os.path.join(root, "data", "logs"),
    ]
    
    for directory in dirs:
        os.makedirs(directory, exist_ok=True)
