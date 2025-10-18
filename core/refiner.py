"""
Prompt Refiner
Applies structured rules to expand and enrich prompts
"""

import random
import json
import os
from typing import List, Dict


def refine_prompt(prompt: str, analysis: Dict[str, str], num_variants: int = 3) -> List[str]:
    """
    Refines and expands a prompt based on its analysis.
    
    Args:
        prompt (str): The original prompt
        analysis (Dict): Analysis from analyzer.py
        num_variants (int): Number of refined variants to generate
        
    Returns:
        List of refined prompt variants
    """
    # Style addons based on modality
    style_addons = {
        "image": [
            "Use high resolution, professional composition",
            "Add specific lighting conditions (golden hour, dramatic, soft)",
            "Include artistic style reference (photorealistic, impressionist, cinematic)",
            "Specify camera angle and perspective",
            "Add color palette and mood descriptors"
        ],
        "text": [
            "Use clear structure and vivid detail",
            "Add sensory language and realism",
            "Maintain coherence and emotional balance",
            "Include context and intended outcome",
            "Define target audience and purpose"
        ],
        "code": [
            "Specify programming language and version",
            "Include error handling requirements",
            "Define input/output specifications",
            "Add performance and efficiency constraints",
            "Mention coding style and conventions"
        ],
        "video": [
            "Specify duration and pacing",
            "Add scene transitions and flow",
            "Include audio/music preferences",
            "Define visual style and effects",
            "Specify camera movements"
        ],
        "general": [
            "Add specific requirements and constraints",
            "Include context and background information",
            "Define success criteria",
            "Specify format and structure"
        ]
    }
    
    # Tone-specific enhancements
    tone_enhancements = {
        "formal": "Maintain professional language and structure",
        "creative": "Emphasize originality and artistic expression",
        "technical": "Include precise specifications and measurements",
        "casual": "Keep language accessible and friendly",
        "neutral": "Balance clarity with expressiveness"
    }
    
    # Get appropriate style addons for the modality
    addons = style_addons.get(analysis["modality"], style_addons["general"])
    
    refined_variants = []
    
    for i in range(num_variants):
        # Select different addons for variety
        addon = addons[i % len(addons)]
        tone_enhancement = tone_enhancements.get(analysis["tone"], "")
        
        # Build refined prompt with structured additions
        refined = f"{prompt.strip()}"
        
        # Add modality and tone context
        if i == 0:
            # Variant 1: Basic enhancement
            refined += f". [{analysis['tone'].capitalize()} tone, {analysis['modality']} context]. {addon}"
        elif i == 1:
            # Variant 2: Detailed enhancement
            refined += f". Context: {analysis['modality']} generation with {analysis['tone']} tone. Requirements: {addon} {tone_enhancement}"
        else:
            # Variant 3: Creative restructure
            refined = f"Create a {analysis['tone']} {analysis['modality']} about {analysis['subject']}. Original intent: {prompt.strip()}. Style note: {addon}"
        
        refined_variants.append(refined)
    
    # Add a fourth variant that combines best practices
    if num_variants > 3:
        best_practices = f"{prompt.strip()}. [Type: {analysis['modality']} | Tone: {analysis['tone']} | Subject: {analysis['subject']}]. Enhancement: {random.choice(addons)} {tone_enhancements.get(analysis['tone'], '')}"
        refined_variants.append(best_practices)
    
    return refined_variants


def apply_template(prompt: str, template_name: str = None) -> str:
    """
    Applies a predefined template to enhance the prompt.
    
    Args:
        prompt (str): Original prompt
        template_name (str): Name of template to apply
        
    Returns:
        Enhanced prompt with template structure
    """
    templates = {
        "detailed_image": "Create a detailed {prompt}, with emphasis on: lighting, composition, color palette, artistic style, and mood",
        "story_outline": "Write {prompt}, including: setting, characters, conflict, plot progression, and resolution",
        "code_spec": "Develop {prompt}, ensuring: clean code structure, error handling, documentation, testing, and efficiency",
        "professional": "Produce {prompt} in a professional manner, focusing on: clarity, accuracy, thoroughness, and presentation"
    }
    
    if template_name and template_name in templates:
        return templates[template_name].format(prompt=prompt)
    
    return prompt


def expand_with_context(prompt: str, context: Dict[str, any] = None) -> str:
    """
    Expands a prompt with additional context information.
    
    Args:
        prompt (str): Original prompt
        context (Dict): Additional context like style, audience, purpose
        
    Returns:
        Expanded prompt
    """
    if not context:
        return prompt
    
    expansions = []
    
    if "style" in context:
        expansions.append(f"Style: {context['style']}")
    
    if "audience" in context:
        expansions.append(f"Target audience: {context['audience']}")
    
    if "purpose" in context:
        expansions.append(f"Purpose: {context['purpose']}")
    
    if "constraints" in context:
        expansions.append(f"Constraints: {context['constraints']}")
    
    if expansions:
        return f"{prompt}. {'. '.join(expansions)}"
    
    return prompt
