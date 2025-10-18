"""
Prompt Analyzer
Detects modality, intent, tone, and subject of prompts
"""

import re
from typing import Dict


def analyze_prompt(prompt: str) -> Dict[str, str]:
    """
    Analyzes a prompt to determine its modality, tone, and subject.
    
    Args:
        prompt (str): The input prompt to analyze
        
    Returns:
        Dict containing modality, tone, and subject
    """
    prompt_lower = prompt.lower()
    
    # Detect modality
    modality = (
        "image" if any(x in prompt_lower for x in ["photo", "render", "image", "picture", "visual", "illustration"]) else
        "video" if any(x in prompt_lower for x in ["video", "animation", "motion", "clip"]) else
        "text" if any(x in prompt_lower for x in ["story", "essay", "write", "article", "paragraph"]) else
        "code" if any(x in prompt_lower for x in ["python", "code", "script", "function", "program"]) else
        "general"
    )
    
    # Detect tone
    tone = (
        "formal" if any(x in prompt_lower for x in ["report", "professional", "academic", "formal", "business"]) else
        "creative" if any(x in prompt_lower for x in ["imagine", "create", "fantasy", "artistic", "dream"]) else
        "technical" if any(x in prompt_lower for x in ["technical", "precise", "detailed", "specific"]) else
        "casual" if any(x in prompt_lower for x in ["casual", "friendly", "simple", "easy"]) else
        "neutral"
    )
    
    # Extract subject
    subject_match = re.findall(r"(?:of|about|on|featuring|showing)\s+([a-zA-Z0-9\s\-]+)", prompt_lower)
    subject = subject_match[0].strip() if subject_match else "concept"
    
    # Detect intent
    intent = (
        "creation" if any(x in prompt_lower for x in ["create", "generate", "make", "build"]) else
        "modification" if any(x in prompt_lower for x in ["change", "modify", "edit", "improve"]) else
        "description" if any(x in prompt_lower for x in ["describe", "explain", "tell"]) else
        "analysis" if any(x in prompt_lower for x in ["analyze", "evaluate", "assess"]) else
        "general"
    )
    
    # Detect complexity level
    word_count = len(prompt.split())
    complexity = (
        "simple" if word_count < 10 else
        "moderate" if word_count < 30 else
        "complex"
    )
    
    return {
        "modality": modality,
        "tone": tone,
        "subject": subject,
        "intent": intent,
        "complexity": complexity,
        "word_count": word_count
    }


def get_improvement_suggestions(analysis: Dict[str, str]) -> list:
    """
    Provides suggestions for improving a prompt based on its analysis.
    
    Args:
        analysis (Dict): The analysis result from analyze_prompt
        
    Returns:
        List of improvement suggestions
    """
    suggestions = []
    
    if analysis["complexity"] == "simple":
        suggestions.append("Consider adding more detail and context")
    
    if analysis["modality"] == "general":
        suggestions.append("Specify the output format (image, text, code, etc.)")
    
    if analysis["tone"] == "neutral" and analysis["modality"] in ["image", "text"]:
        suggestions.append("Define a specific tone or style")
    
    if analysis["subject"] == "concept":
        suggestions.append("Be more specific about the subject matter")
    
    return suggestions
