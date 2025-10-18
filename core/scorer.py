"""
Prompt Scorer
Heuristic and ML-based scoring system for prompt quality
"""

import re
from typing import Dict, Tuple


def score_prompt(prompt: str, analysis: Dict[str, str] = None) -> float:
    """
    Scores a prompt based on multiple quality metrics.
    
    Args:
        prompt (str): The prompt to score
        analysis (Dict): Optional analysis data for context-aware scoring
        
    Returns:
        Score between 0.0 and 1.0
    """
    scores = []
    
    # 1. Length score (optimal range: 50-200 characters)
    length = len(prompt)
    if length < 50:
        length_score = length / 50 * 0.7  # Penalize very short prompts
    elif length <= 200:
        length_score = 1.0
    else:
        length_score = max(0.7, 1.0 - (length - 200) / 500)  # Gradual penalty for very long
    scores.append(length_score)
    
    # 2. Structural richness (presence of descriptive words)
    descriptive_keywords = len(re.findall(
        r"\b(of|with|in|using|for|featuring|including|containing|showing|about|like|as)\b",
        prompt.lower()
    ))
    structure_score = min(descriptive_keywords / 5, 1.0)
    scores.append(structure_score)
    
    # 3. Specificity score (presence of specific terms)
    specific_terms = len(re.findall(
        r"\b(detailed|specific|high|low|bright|dark|large|small|modern|vintage|professional|casual)\b",
        prompt.lower()
    ))
    specificity_score = min(specific_terms / 3, 1.0)
    scores.append(specificity_score)
    
    # 4. Clarity penalty (ambiguous or unclear elements)
    clarity_penalty = 0.0
    unclear_markers = ["??", "undefined", "maybe", "somehow", "whatever", "something"]
    for marker in unclear_markers:
        if marker in prompt.lower():
            clarity_penalty += 0.1
    clarity_score = max(0, 1.0 - clarity_penalty)
    scores.append(clarity_score)
    
    # 5. Complexity score (variety of concepts)
    words = prompt.split()
    unique_words = len(set(word.lower() for word in words if len(word) > 3))
    complexity_score = min(unique_words / 15, 1.0)
    scores.append(complexity_score)
    
    # 6. Action verb presence (indicates clear intent)
    action_verbs = re.findall(
        r"\b(create|generate|make|write|draw|design|build|develop|produce|craft|render)\b",
        prompt.lower()
    )
    action_score = min(len(action_verbs) / 2, 1.0)
    scores.append(action_score)
    
    # Calculate weighted average
    weights = [0.15, 0.20, 0.20, 0.15, 0.15, 0.15]  # Total = 1.0
    final_score = sum(s * w for s, w in zip(scores, weights))
    
    # Bonus for context-aware scoring
    if analysis:
        if analysis.get("modality") != "general":
            final_score += 0.05
        if analysis.get("tone") != "neutral":
            final_score += 0.05
        if analysis.get("complexity") == "complex":
            final_score += 0.05
    
    return round(min(final_score, 1.0), 2)


def get_detailed_scores(prompt: str) -> Dict[str, Tuple[float, str]]:
    """
    Returns detailed breakdown of all scoring metrics.
    
    Args:
        prompt (str): The prompt to score
        
    Returns:
        Dictionary with metric names, scores, and explanations
    """
    length = len(prompt)
    
    # Length score
    if length < 50:
        length_score = length / 50 * 0.7
        length_note = "Too short - add more detail"
    elif length <= 200:
        length_score = 1.0
        length_note = "Optimal length"
    else:
        length_score = max(0.7, 1.0 - (length - 200) / 500)
        length_note = "Consider being more concise"
    
    # Structure score
    descriptive_keywords = len(re.findall(
        r"\b(of|with|in|using|for|featuring|including|containing|showing|about|like|as)\b",
        prompt.lower()
    ))
    structure_score = min(descriptive_keywords / 5, 1.0)
    structure_note = f"Found {descriptive_keywords} structural keywords"
    
    # Specificity score
    specific_terms = len(re.findall(
        r"\b(detailed|specific|high|low|bright|dark|large|small|modern|vintage|professional|casual)\b",
        prompt.lower()
    ))
    specificity_score = min(specific_terms / 3, 1.0)
    specificity_note = f"Found {specific_terms} specific descriptors"
    
    # Clarity score
    unclear_markers = ["??", "undefined", "maybe", "somehow", "whatever", "something"]
    unclear_found = [m for m in unclear_markers if m in prompt.lower()]
    clarity_score = max(0, 1.0 - len(unclear_found) * 0.1)
    clarity_note = "Clear" if not unclear_found else f"Unclear terms: {', '.join(unclear_found)}"
    
    # Action score
    action_verbs = re.findall(
        r"\b(create|generate|make|write|draw|design|build|develop|produce|craft|render)\b",
        prompt.lower()
    )
    action_score = min(len(action_verbs) / 2, 1.0)
    action_note = f"Found {len(action_verbs)} action verbs"
    
    return {
        "length": (round(length_score, 2), length_note),
        "structure": (round(structure_score, 2), structure_note),
        "specificity": (round(specificity_score, 2), specificity_note),
        "clarity": (round(clarity_score, 2), clarity_note),
        "action": (round(action_score, 2), action_note)
    }


def compare_prompts(prompt1: str, prompt2: str) -> Dict[str, any]:
    """
    Compares two prompts and returns which is better and why.
    
    Args:
        prompt1 (str): First prompt
        prompt2 (str): Second prompt
        
    Returns:
        Comparison results with winner and reasoning
    """
    score1 = score_prompt(prompt1)
    score2 = score_prompt(prompt2)
    
    details1 = get_detailed_scores(prompt1)
    details2 = get_detailed_scores(prompt2)
    
    winner = "Prompt 1" if score1 > score2 else "Prompt 2" if score2 > score1 else "Tie"
    
    differences = {}
    for metric in details1.keys():
        diff = details2[metric][0] - details1[metric][0]
        if abs(diff) > 0.1:
            differences[metric] = diff
    
    return {
        "winner": winner,
        "score1": score1,
        "score2": score2,
        "difference": abs(score1 - score2),
        "key_differences": differences
    }
