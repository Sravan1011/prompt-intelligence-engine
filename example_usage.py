"""
Example Usage of Prompt Intelligence Engine
Demonstrates various ways to use the PIE system
"""

from core.pipeline import (
    process_prompt, 
    process_prompt_detailed, 
    compare_prompts,
    batch_process
)
from core.analyzer import analyze_prompt
from core.scorer import score_prompt, get_detailed_scores
from core.utils import format_score


def example_basic_refinement():
    """Example 1: Basic prompt refinement"""
    print("=" * 70)
    print("EXAMPLE 1: Basic Prompt Refinement")
    print("=" * 70)
    
    prompt = "cat photo"
    print(f"\nOriginal: {prompt}")
    
    results = process_prompt(prompt, num_variants=3)
    
    print("\nRefined Variants:")
    for i, (variant, score) in enumerate(results, 1):
        print(f"\n{i}. Score: {format_score(score, 'percentage')}")
        print(f"   {variant}")
    
    print("\n" + "=" * 70 + "\n")


def example_detailed_analysis():
    """Example 2: Detailed analysis with full breakdown"""
    print("=" * 70)
    print("EXAMPLE 2: Detailed Analysis")
    print("=" * 70)
    
    prompt = "write about artificial intelligence"
    print(f"\nOriginal: {prompt}")
    
    result = process_prompt_detailed(prompt, num_variants=3)
    
    if result["valid"]:
        # Show analysis
        analysis = result["original"]["analysis"]
        print("\nAnalysis:")
        print(f"  Modality: {analysis['modality']}")
        print(f"  Tone: {analysis['tone']}")
        print(f"  Intent: {analysis['intent']}")
        print(f"  Complexity: {analysis['complexity']}")
        
        # Show original score breakdown
        print(f"\nOriginal Score: {result['original']['score']}")
        detailed = result["original"]["detailed_scores"]
        print("\nScore Breakdown:")
        for metric, (score, note) in detailed.items():
            print(f"  {metric.capitalize():12} {format_score(score, 'bar')}  {note}")
        
        # Show best variant
        best = result["best_variant"]
        print(f"\nBest Variant (Score: {best['score']}, +{best['improvement']}):")
        print(f"  {best['prompt']}")
    
    print("\n" + "=" * 70 + "\n")


def example_comparison():
    """Example 3: Compare two prompts"""
    print("=" * 70)
    print("EXAMPLE 3: Prompt Comparison")
    print("=" * 70)
    
    prompt1 = "sunset"
    prompt2 = "professional photograph of a dramatic sunset with golden hour lighting"
    
    print(f"\nPrompt 1: {prompt1}")
    print(f"Prompt 2: {prompt2}")
    
    comparison = compare_prompts(prompt1, prompt2)
    
    print(f"\nPrompt 1 Score: {comparison['prompt1']['score']}")
    print(f"Prompt 2 Score: {comparison['prompt2']['score']}")
    print(f"\nWinner: {comparison['winner']}")
    print(f"Difference: {comparison['score_difference']:.2f}")
    
    print("\n" + "=" * 70 + "\n")


def example_batch_processing():
    """Example 4: Batch process multiple prompts"""
    print("=" * 70)
    print("EXAMPLE 4: Batch Processing")
    print("=" * 70)
    
    prompts = [
        "cat photo",
        "write a story",
        "Python sort function",
        "fantasy landscape"
    ]
    
    print(f"\nProcessing {len(prompts)} prompts...\n")
    
    results = batch_process(prompts, num_variants=2)
    
    for i, result in enumerate(results, 1):
        if result["valid"]:
            original_score = result["original"]["score"]
            best_score = result["best_variant"]["score"]
            improvement = result["best_variant"]["improvement"]
            
            print(f"{i}. '{result['original']['prompt']}'")
            print(f"   Original: {format_score(original_score, 'percentage')}")
            print(f"   Best: {format_score(best_score, 'percentage')} (+{improvement})")
        else:
            print(f"{i}. Error: {result.get('error', 'Unknown')}")
        print()
    
    print("=" * 70 + "\n")


def example_different_modalities():
    """Example 5: Refine prompts for different modalities"""
    print("=" * 70)
    print("EXAMPLE 5: Different Modalities")
    print("=" * 70)
    
    prompts = {
        "Image": "mountain landscape",
        "Text": "explain quantum computing",
        "Code": "data validation function",
        "Video": "drone footage of city"
    }
    
    for modality, prompt in prompts.items():
        print(f"\n{modality} Prompt: '{prompt}'")
        
        # Analyze
        analysis = analyze_prompt(prompt)
        print(f"  Detected: {analysis['modality']} | Tone: {analysis['tone']}")
        
        # Get best refinement
        results = process_prompt(prompt, num_variants=1)
        best_variant, score = results[0]
        
        print(f"  Score: {format_score(score, 'percentage')}")
        print(f"  Refined: {best_variant[:100]}...")
    
    print("\n" + "=" * 70 + "\n")


def example_score_analysis():
    """Example 6: Detailed score analysis"""
    print("=" * 70)
    print("EXAMPLE 6: Score Analysis")
    print("=" * 70)
    
    prompts = [
        "cat",  # Simple
        "create a photo of a cat",  # Basic
        "create a professional photograph of a cat with detailed fur texture"  # Detailed
    ]
    
    print("\nComparing prompt quality:\n")
    
    for prompt in prompts:
        score = score_prompt(prompt)
        grade = format_score(score, "grade")
        detailed = get_detailed_scores(prompt)
        
        print(f"Prompt: '{prompt}'")
        print(f"Score: {format_score(score, 'bar')} [{grade}]")
        print(f"Length: {len(prompt)} chars")
        
        # Show weakest metric
        weakest_metric = min(detailed.items(), key=lambda x: x[1][0])
        print(f"Weakest: {weakest_metric[0]} ({weakest_metric[1][0]}) - {weakest_metric[1][1]}")
        print()
    
    print("=" * 70 + "\n")


def main():
    """Run all examples"""
    print("\n")
    print("🧠" * 35)
    print("PROMPT INTELLIGENCE ENGINE - EXAMPLE USAGE")
    print("🧠" * 35)
    print("\n")
    
    examples = [
        ("Basic Refinement", example_basic_refinement),
        ("Detailed Analysis", example_detailed_analysis),
        ("Prompt Comparison", example_comparison),
        ("Batch Processing", example_batch_processing),
        ("Different Modalities", example_different_modalities),
        ("Score Analysis", example_score_analysis)
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        print(f"\n{'█' * 70}")
        print(f"Running Example {i}: {name}")
        print(f"{'█' * 70}\n")
        
        try:
            func()
        except Exception as e:
            print(f"Error in {name}: {e}")
        
        if i < len(examples):
            input("Press Enter to continue to next example...")
    
    print("\n" + "=" * 70)
    print("All examples completed!")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
