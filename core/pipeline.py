"""
Pipeline Orchestrator
Coordinates the full prompt intelligence flow
"""

from typing import List, Tuple, Dict
from core.analyzer import analyze_prompt, get_improvement_suggestions
from core.refiner import refine_prompt
from core.scorer import score_prompt, get_detailed_scores
from core.evaluator import evaluate_prompt, generate_report
from core.utils import log_interaction, clean_prompt, validate_prompt


def process_prompt(prompt: str, num_variants: int = 3, verbose: bool = False) -> List[Tuple[str, float]]:
    """
    Main pipeline: analyzes, refines, and scores a prompt.
    
    Args:
        prompt (str): Original user prompt
        num_variants (int): Number of refined variants to generate
        verbose (bool): If True, returns detailed information
        
    Returns:
        List of tuples (refined_prompt, score) sorted by score
    """
    # Validate and clean prompt
    is_valid, error_msg = validate_prompt(prompt)
    if not is_valid:
        raise ValueError(f"Invalid prompt: {error_msg}")
    
    prompt = clean_prompt(prompt)
    
    # Step 1: Analyze the prompt
    analysis = analyze_prompt(prompt)
    
    # Step 2: Refine the prompt
    refined_variants = refine_prompt(prompt, analysis, num_variants)
    
    # Step 3: Score each variant
    scored_variants = []
    for variant in refined_variants:
        score = score_prompt(variant, analysis)
        scored_variants.append((variant, score))
    
    # Step 4: Sort by score (highest first)
    scored_variants.sort(key=lambda x: x[1], reverse=True)
    
    # Log the interaction
    prompts = [v[0] for v in scored_variants]
    scores = [v[1] for v in scored_variants]
    log_interaction(prompt, prompts, scores, analysis)
    
    return scored_variants


def process_prompt_detailed(prompt: str, num_variants: int = 3) -> Dict:
    """
    Detailed pipeline that returns full analysis, scoring, and evaluation.
    
    Args:
        prompt (str): Original user prompt
        num_variants (int): Number of refined variants to generate
        
    Returns:
        Dictionary with complete analysis and results
    """
    # Validate and clean
    is_valid, error_msg = validate_prompt(prompt)
    if not is_valid:
        return {
            "error": error_msg,
            "valid": False
        }
    
    prompt = clean_prompt(prompt)
    
    # Analyze
    analysis = analyze_prompt(prompt)
    suggestions = get_improvement_suggestions(analysis)
    
    # Score original prompt
    original_score = score_prompt(prompt, analysis)
    original_detailed_scores = get_detailed_scores(prompt)
    
    # Evaluate original
    original_evaluation = evaluate_prompt(prompt, analysis, original_score)
    
    # Refine
    refined_variants = refine_prompt(prompt, analysis, num_variants)
    
    # Score and evaluate each variant
    variants_data = []
    for variant in refined_variants:
        variant_score = score_prompt(variant, analysis)
        variant_evaluation = evaluate_prompt(variant, analysis, variant_score)
        variants_data.append({
            "prompt": variant,
            "score": variant_score,
            "evaluation": variant_evaluation,
            "improvement": round(variant_score - original_score, 2)
        })
    
    # Sort by score
    variants_data.sort(key=lambda x: x["score"], reverse=True)
    
    # Log interaction
    prompts = [v["prompt"] for v in variants_data]
    scores = [v["score"] for v in variants_data]
    log_interaction(prompt, prompts, scores, analysis)
    
    return {
        "valid": True,
        "original": {
            "prompt": prompt,
            "score": original_score,
            "detailed_scores": original_detailed_scores,
            "evaluation": original_evaluation,
            "analysis": analysis,
            "suggestions": suggestions
        },
        "variants": variants_data,
        "best_variant": variants_data[0] if variants_data else None
    }


def compare_prompts(prompt1: str, prompt2: str) -> Dict:
    """
    Compares two prompts side-by-side.
    
    Args:
        prompt1 (str): First prompt
        prompt2 (str): Second prompt
        
    Returns:
        Comparison results
    """
    # Process both prompts
    result1 = process_prompt_detailed(prompt1, num_variants=1)
    result2 = process_prompt_detailed(prompt2, num_variants=1)
    
    if not result1["valid"] or not result2["valid"]:
        return {
            "error": "One or both prompts are invalid",
            "prompt1_valid": result1["valid"],
            "prompt2_valid": result2["valid"]
        }
    
    score1 = result1["original"]["score"]
    score2 = result2["original"]["score"]
    
    winner = "Prompt 1" if score1 > score2 else "Prompt 2" if score2 > score1 else "Tie"
    
    return {
        "prompt1": {
            "text": prompt1,
            "score": score1,
            "analysis": result1["original"]["analysis"],
            "evaluation": result1["original"]["evaluation"]
        },
        "prompt2": {
            "text": prompt2,
            "score": score2,
            "analysis": result2["original"]["analysis"],
            "evaluation": result2["original"]["evaluation"]
        },
        "winner": winner,
        "score_difference": abs(score1 - score2)
    }


def batch_process(prompts: List[str], num_variants: int = 3) -> List[Dict]:
    """
    Processes multiple prompts in batch.
    
    Args:
        prompts (List[str]): List of prompts to process
        num_variants (int): Number of variants per prompt
        
    Returns:
        List of results for each prompt
    """
    results = []
    
    for i, prompt in enumerate(prompts):
        try:
            result = process_prompt_detailed(prompt, num_variants)
            result["index"] = i
            results.append(result)
        except Exception as e:
            results.append({
                "index": i,
                "error": str(e),
                "valid": False,
                "original_prompt": prompt
            })
    
    return results


def generate_full_report(prompt: str) -> str:
    """
    Generates a comprehensive text report for a prompt.
    
    Args:
        prompt (str): Prompt to analyze
        
    Returns:
        Formatted report string
    """
    result = process_prompt_detailed(prompt, num_variants=3)
    
    if not result["valid"]:
        return f"ERROR: {result.get('error', 'Invalid prompt')}"
    
    original = result["original"]
    variants = result["variants"]
    
    # Generate report using evaluator
    report = generate_report(
        prompt, 
        original["analysis"], 
        original["score"], 
        original["evaluation"]
    )
    
    # Add refined variants section
    report += "\n\nREFINED VARIANTS:\n"
    report += "=" * 60 + "\n"
    
    for i, variant in enumerate(variants, 1):
        report += f"\nVariant {i} (Score: {variant['score']}, "
        report += f"Improvement: +{variant['improvement']})\n"
        report += f"{'-' * 60}\n"
        report += f"{variant['prompt']}\n"
        report += f"Grade: {variant['evaluation']['grade']} | "
        report += f"Quality: {variant['evaluation']['quality']}\n"
    
    report += "\n" + "=" * 60
    report += "\nBEST VARIANT: Variant 1"
    report += "\n" + "=" * 60
    
    return report
