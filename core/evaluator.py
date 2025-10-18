"""
Prompt Evaluator
Evaluates prompt effectiveness and provides feedback
"""

from typing import Dict, List, Tuple
import re


def evaluate_prompt(prompt: str, analysis: Dict[str, str], score: float) -> Dict[str, any]:
    """
    Comprehensive evaluation of a prompt with actionable feedback.
    
    Args:
        prompt (str): The prompt to evaluate
        analysis (Dict): Analysis from analyzer.py
        score (float): Score from scorer.py
        
    Returns:
        Evaluation results with grade, feedback, and recommendations
    """
    # Assign letter grade
    if score >= 0.9:
        grade = "A+"
        quality = "Excellent"
    elif score >= 0.8:
        grade = "A"
        quality = "Very Good"
    elif score >= 0.7:
        grade = "B"
        quality = "Good"
    elif score >= 0.6:
        grade = "C"
        quality = "Fair"
    elif score >= 0.5:
        grade = "D"
        quality = "Needs Improvement"
    else:
        grade = "F"
        quality = "Poor"
    
    # Generate specific feedback
    feedback = []
    recommendations = []
    
    # Check length
    word_count = analysis.get("word_count", len(prompt.split()))
    if word_count < 5:
        feedback.append("❌ Prompt is too short and lacks detail")
        recommendations.append("Expand your prompt with more descriptive terms")
    elif word_count > 50:
        feedback.append("⚠️ Prompt might be too verbose")
        recommendations.append("Consider focusing on key elements")
    else:
        feedback.append("✓ Length is appropriate")
    
    # Check modality
    if analysis.get("modality") == "general":
        feedback.append("⚠️ Output modality not specified")
        recommendations.append("Clarify if you want an image, text, code, etc.")
    else:
        feedback.append(f"✓ Clear modality: {analysis.get('modality')}")
    
    # Check tone
    if analysis.get("tone") == "neutral":
        feedback.append("⚠️ No specific tone detected")
        recommendations.append("Define desired tone (formal, creative, technical, etc.)")
    else:
        feedback.append(f"✓ Defined tone: {analysis.get('tone')}")
    
    # Check for action verbs
    action_verbs = re.findall(
        r"\b(create|generate|make|write|draw|design|build|develop|produce|craft|render)\b",
        prompt.lower()
    )
    if not action_verbs:
        feedback.append("⚠️ No clear action verb found")
        recommendations.append("Start with a clear action: 'Create...', 'Generate...', etc.")
    else:
        feedback.append(f"✓ Clear intent with action: '{action_verbs[0]}'")
    
    # Check for specificity
    specific_terms = len(re.findall(
        r"\b(detailed|specific|high|low|bright|dark|large|small|modern|vintage|professional|casual|cinematic|realistic)\b",
        prompt.lower()
    ))
    if specific_terms < 2:
        feedback.append("⚠️ Lacks specific descriptors")
        recommendations.append("Add specific details about style, quality, or characteristics")
    else:
        feedback.append(f"✓ Good specificity with {specific_terms} descriptors")
    
    # Check for unclear elements
    unclear_markers = ["??", "undefined", "maybe", "somehow", "whatever"]
    unclear_found = [m for m in unclear_markers if m in prompt.lower()]
    if unclear_found:
        feedback.append(f"❌ Contains unclear terms: {', '.join(unclear_found)}")
        recommendations.append("Remove vague language and be more specific")
    else:
        feedback.append("✓ Clear and unambiguous language")
    
    # Generate strengths and weaknesses
    strengths = [f for f in feedback if f.startswith("✓")]
    weaknesses = [f for f in feedback if f.startswith("❌") or f.startswith("⚠️")]
    
    return {
        "grade": grade,
        "quality": quality,
        "score": score,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "recommendations": recommendations,
        "detailed_feedback": feedback
    }


def get_best_practices(modality: str) -> List[str]:
    """
    Returns best practices for a specific modality.
    
    Args:
        modality (str): The prompt modality (image, text, code, etc.)
        
    Returns:
        List of best practice tips
    """
    practices = {
        "image": [
            "Specify artistic style (photorealistic, oil painting, digital art)",
            "Include lighting details (golden hour, studio lighting, dramatic shadows)",
            "Define composition (close-up, wide angle, rule of thirds)",
            "Add mood and atmosphere descriptors",
            "Specify quality (4K, high resolution, detailed)",
            "Mention color palette if important",
            "Include negative prompts to avoid unwanted elements"
        ],
        "text": [
            "Define the format (essay, story, article, list)",
            "Specify target audience",
            "Include word count or length requirements",
            "Define tone and style",
            "Mention structure requirements",
            "Include examples if helpful",
            "Specify point of view (first-person, third-person)"
        ],
        "code": [
            "Specify programming language and version",
            "Define input/output requirements",
            "Include error handling needs",
            "Mention performance requirements",
            "Specify coding style/conventions",
            "Include testing requirements",
            "Add documentation needs"
        ],
        "video": [
            "Specify duration",
            "Define scene composition",
            "Include camera movements",
            "Mention pacing and rhythm",
            "Specify visual effects",
            "Include audio/music preferences",
            "Define transitions"
        ]
    }
    
    return practices.get(modality, [
        "Be specific and clear",
        "Include context and background",
        "Define success criteria",
        "Specify format and structure",
        "Add relevant constraints"
    ])


def suggest_improvements(prompt: str, analysis: Dict[str, str], evaluation: Dict[str, any]) -> List[str]:
    """
    Generates specific improvement suggestions based on evaluation.
    
    Args:
        prompt (str): Original prompt
        analysis (Dict): Prompt analysis
        evaluation (Dict): Prompt evaluation
        
    Returns:
        List of concrete improvement suggestions
    """
    suggestions = []
    
    # If score is low, give priority improvements
    if evaluation["score"] < 0.6:
        suggestions.append("🔥 PRIORITY: Rewrite prompt with more structure and detail")
    
    # Add modality-specific suggestions
    if analysis.get("modality") != "general":
        best_practices = get_best_practices(analysis["modality"])
        suggestions.append(f"Apply {analysis['modality']} best practices:")
        suggestions.extend([f"  • {bp}" for bp in best_practices[:3]])
    
    # Add evaluation recommendations
    suggestions.extend(evaluation.get("recommendations", []))
    
    return suggestions


def generate_report(prompt: str, analysis: Dict, score: float, evaluation: Dict) -> str:
    """
    Generates a comprehensive evaluation report.
    
    Args:
        prompt (str): Original prompt
        analysis (Dict): Prompt analysis
        score (float): Prompt score
        evaluation (Dict): Prompt evaluation
        
    Returns:
        Formatted report string
    """
    report = []
    report.append("=" * 60)
    report.append("PROMPT EVALUATION REPORT")
    report.append("=" * 60)
    report.append(f"\nOriginal Prompt: {prompt}\n")
    report.append(f"Grade: {evaluation['grade']} | Quality: {evaluation['quality']} | Score: {score}/1.0\n")
    
    report.append("ANALYSIS:")
    report.append(f"  • Modality: {analysis.get('modality', 'N/A')}")
    report.append(f"  • Tone: {analysis.get('tone', 'N/A')}")
    report.append(f"  • Intent: {analysis.get('intent', 'N/A')}")
    report.append(f"  • Complexity: {analysis.get('complexity', 'N/A')}")
    
    report.append("\nSTRENGTHS:")
    for strength in evaluation.get("strengths", []):
        report.append(f"  {strength}")
    
    if evaluation.get("weaknesses"):
        report.append("\nWEAKNESSES:")
        for weakness in evaluation.get("weaknesses", []):
            report.append(f"  {weakness}")
    
    if evaluation.get("recommendations"):
        report.append("\nRECOMMENDATIONS:")
        for rec in evaluation.get("recommendations", []):
            report.append(f"  • {rec}")
    
    report.append("\n" + "=" * 60)
    
    return "\n".join(report)
