"""
Prompt Intelligence Engine (PIE)
Claude-Inspired Prompt Refinement CLI

Main entry point for the application
"""

import sys
from core.pipeline import process_prompt, process_prompt_detailed, generate_full_report
from core.utils import colorize_text, create_banner, format_score, ensure_data_dirs


def print_welcome():
    """Print welcome banner"""
    banner = create_banner("🧠 PROMPT INTELLIGENCE ENGINE", 70, "=")
    print(colorize_text(banner, "cyan"))
    print(colorize_text("Claude-Inspired Prompt Refinement System", "bold"))
    print(colorize_text("Model-Agnostic | Open Source | Powerful\n", "white"))
    print("Commands:")
    print("  • Enter your prompt to refine it")
    print("  • Type 'detailed' for comprehensive analysis")
    print("  • Type 'report' for full evaluation report")
    print("  • Type 'help' for more options")
    print("  • Type 'exit' or 'quit' to exit\n")
    print("=" * 70 + "\n")


def print_help():
    """Print help information"""
    help_text = """
╔══════════════════════════════════════════════════════════════════╗
║                      HELP & COMMANDS                             ║
╚══════════════════════════════════════════════════════════════════╝

BASIC USAGE:
  Simply type your prompt and press Enter to get refined versions.
  
COMMANDS:
  help          - Show this help message
  detailed      - Toggle detailed analysis mode (shows scores breakdown)
  report        - Toggle full report mode (comprehensive evaluation)
  clear         - Clear the screen
  exit/quit     - Exit the application
  
MODES:
  • Normal Mode:   Shows 3 refined variants with scores
  • Detailed Mode: Includes analysis, scoring breakdown, and suggestions
  • Report Mode:   Full evaluation report with recommendations
  
TIPS:
  ✓ Be specific about what you want
  ✓ Include context and constraints
  ✓ Specify the output format (image, text, code)
  ✓ Define the style or tone you need
  ✓ Add quality requirements

EXAMPLES:
  "Create a sunset photo"
  → Gets refined to professional photography prompt
  
  "Write about AI"
  → Gets expanded with structure, audience, and style
  
  "Sort function in Python"
  → Gets enhanced with specifications and best practices
  
═══════════════════════════════════════════════════════════════════
"""
    print(help_text)


def print_results_simple(prompt, results):
    """Print simple results"""
    print(colorize_text(f"\n📝 Original: {prompt}", "yellow"))
    print(colorize_text(f"{'=' * 70}\n", "white"))
    
    print(colorize_text("✨ REFINED VARIANTS:\n", "green"))
    
    for i, (variant, score) in enumerate(results, 1):
        score_bar = format_score(score, "bar")
        grade = format_score(score, "grade")
        
        print(colorize_text(f"Variant {i} [{grade}]", "bold"))
        print(colorize_text(f"Score: {score_bar}", "cyan"))
        print(f"{variant}\n")
    
    best_variant, best_score = results[0]
    print(colorize_text(f"🏆 Best: Variant 1 (Score: {best_score})", "green"))
    print(colorize_text(f"{'=' * 70}\n", "white"))


def print_results_detailed(result):
    """Print detailed results"""
    if not result.get("valid"):
        print(colorize_text(f"❌ Error: {result.get('error', 'Invalid prompt')}", "red"))
        return
    
    original = result["original"]
    variants = result["variants"]
    
    # Original prompt analysis
    print(colorize_text(f"\n📝 Original Prompt: {original['prompt']}", "yellow"))
    print(colorize_text(f"{'=' * 70}", "white"))
    
    # Analysis
    analysis = original["analysis"]
    print(colorize_text("\n🔍 ANALYSIS:", "cyan"))
    print(f"  • Modality:   {colorize_text(analysis['modality'], 'bold')}")
    print(f"  • Tone:       {colorize_text(analysis['tone'], 'bold')}")
    print(f"  • Intent:     {colorize_text(analysis['intent'], 'bold')}")
    print(f"  • Complexity: {colorize_text(analysis['complexity'], 'bold')}")
    print(f"  • Word Count: {analysis['word_count']}")
    
    # Original score
    evaluation = original["evaluation"]
    print(colorize_text(f"\n📊 ORIGINAL SCORE: {format_score(original['score'], 'bar')}", "cyan"))
    print(f"Grade: {evaluation['grade']} | Quality: {evaluation['quality']}")
    
    # Detailed scores
    print(colorize_text("\n📈 Score Breakdown:", "white"))
    detailed_scores = original["detailed_scores"]
    for metric, (score, note) in detailed_scores.items():
        bar = format_score(score, "bar")
        print(f"  {metric.capitalize():12} {bar}  {note}")
    
    # Suggestions
    if original.get("suggestions"):
        print(colorize_text("\n💡 Suggestions:", "yellow"))
        for suggestion in original["suggestions"]:
            print(f"  • {suggestion}")
    
    # Refined variants
    print(colorize_text(f"\n{'=' * 70}", "white"))
    print(colorize_text("✨ REFINED VARIANTS:\n", "green"))
    
    for i, variant_data in enumerate(variants, 1):
        score = variant_data["score"]
        improvement = variant_data["improvement"]
        eval_data = variant_data["evaluation"]
        
        score_bar = format_score(score, "bar")
        grade = format_score(score, "grade")
        
        improvement_text = f"+{improvement}" if improvement > 0 else str(improvement)
        improvement_color = "green" if improvement > 0 else "red" if improvement < 0 else "yellow"
        
        print(colorize_text(f"Variant {i} [{grade}]", "bold"))
        print(colorize_text(f"Score: {score_bar}  Improvement: ", "cyan") + 
              colorize_text(improvement_text, improvement_color))
        print(f"{variant_data['prompt']}\n")
    
    # Best variant
    best = result["best_variant"]
    print(colorize_text(f"🏆 BEST VARIANT: Variant 1", "green"))
    print(colorize_text(f"   Score: {best['score']} | Improvement: +{best['improvement']}", "green"))
    print(colorize_text(f"{'=' * 70}\n", "white"))


def run_cli():
    """Main CLI loop"""
    ensure_data_dirs()
    
    print_welcome()
    
    detailed_mode = False
    report_mode = False
    
    while True:
        try:
            user_input = input(colorize_text("PIE> ", "green")).strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() in ["exit", "quit", "q"]:
                print(colorize_text("\n👋 Thank you for using PIE! Goodbye!\n", "cyan"))
                break
            
            elif user_input.lower() == "help":
                print_help()
                continue
            
            elif user_input.lower() == "detailed":
                detailed_mode = not detailed_mode
                status = "enabled" if detailed_mode else "disabled"
                print(colorize_text(f"✓ Detailed mode {status}\n", "green"))
                continue
            
            elif user_input.lower() == "report":
                report_mode = not report_mode
                status = "enabled" if report_mode else "disabled"
                print(colorize_text(f"✓ Report mode {status}\n", "green"))
                continue
            
            elif user_input.lower() == "clear":
                import os
                os.system('cls' if os.name == 'nt' else 'clear')
                print_welcome()
                continue
            
            # Process the prompt
            print(colorize_text("\n⚙️  Processing...", "yellow"))
            
            if report_mode:
                # Full report mode
                report = generate_full_report(user_input)
                print("\n" + report + "\n")
            
            elif detailed_mode:
                # Detailed mode
                result = process_prompt_detailed(user_input, num_variants=3)
                print_results_detailed(result)
            
            else:
                # Simple mode
                results = process_prompt(user_input, num_variants=3)
                print_results_simple(user_input, results)
        
        except KeyboardInterrupt:
            print(colorize_text("\n\n👋 Interrupted. Goodbye!\n", "cyan"))
            break
        
        except Exception as e:
            print(colorize_text(f"\n❌ Error: {str(e)}\n", "red"))
            print(colorize_text("Please try again or type 'help' for assistance.\n", "yellow"))


def main():
    """Entry point"""
    # Check for command-line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] in ["-h", "--help"]:
            print_help()
            return
        
        # Process prompt from command line
        prompt = " ".join(sys.argv[1:])
        print(colorize_text("🧠 Prompt Intelligence Engine\n", "cyan"))
        
        results = process_prompt(prompt, num_variants=3)
        print_results_simple(prompt, results)
    
    else:
        # Run interactive CLI
        run_cli()


if __name__ == "__main__":
    main()
