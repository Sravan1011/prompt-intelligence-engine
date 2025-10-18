"""
Tests for the refiner module
"""

import pytest
from core.refiner import refine_prompt, apply_template, expand_with_context
from core.analyzer import analyze_prompt


class TestRefiner:
    """Test cases for prompt refinement"""
    
    def test_refine_prompt_generates_variants(self):
        """Test that refiner generates correct number of variants"""
        prompt = "create a photo"
        analysis = analyze_prompt(prompt)
        
        variants = refine_prompt(prompt, analysis, num_variants=3)
        
        assert len(variants) == 3
        assert all(isinstance(v, str) for v in variants)
        assert all(len(v) > len(prompt) for v in variants)
    
    def test_refine_prompt_includes_analysis(self):
        """Test that refinement uses analysis data"""
        prompt = "create a sunset photo"
        analysis = analyze_prompt(prompt)
        
        variants = refine_prompt(prompt, analysis, num_variants=2)
        
        # Variants should mention modality and tone
        for variant in variants:
            assert prompt.strip() in variant or "sunset" in variant.lower()
    
    def test_refine_image_prompt(self):
        """Test refinement of image prompts"""
        prompt = "photo of a cat"
        analysis = analyze_prompt(prompt)
        
        assert analysis["modality"] == "image"
        
        variants = refine_prompt(prompt, analysis, num_variants=3)
        
        # Should include image-specific enhancements
        combined = " ".join(variants).lower()
        assert any(keyword in combined for keyword in ["resolution", "composition", "lighting", "style"])
    
    def test_refine_text_prompt(self):
        """Test refinement of text prompts"""
        prompt = "write a story about space"
        analysis = analyze_prompt(prompt)
        
        assert analysis["modality"] == "text"
        
        variants = refine_prompt(prompt, analysis, num_variants=3)
        
        # Should include text-specific enhancements
        combined = " ".join(variants).lower()
        assert any(keyword in combined for keyword in ["structure", "detail", "context"])
    
    def test_refine_code_prompt(self):
        """Test refinement of code prompts"""
        prompt = "write a Python function to sort data"
        analysis = analyze_prompt(prompt)
        
        assert analysis["modality"] == "code"
        
        variants = refine_prompt(prompt, analysis, num_variants=3)
        
        # Should include code-specific enhancements
        combined = " ".join(variants).lower()
        assert any(keyword in combined for keyword in ["error", "specifications", "documentation"])
    
    def test_apply_template(self):
        """Test template application"""
        prompt = "a sunset"
        
        # Test with template
        detailed = apply_template(prompt, "detailed_image")
        assert prompt in detailed
        assert len(detailed) > len(prompt)
        
        # Test without template (should return original)
        no_template = apply_template(prompt)
        assert no_template == prompt
    
    def test_expand_with_context(self):
        """Test context expansion"""
        prompt = "create an image"
        
        context = {
            "style": "photorealistic",
            "audience": "professional photographers",
            "purpose": "portfolio showcase"
        }
        
        expanded = expand_with_context(prompt, context)
        
        assert prompt in expanded
        assert "photorealistic" in expanded
        assert "professional photographers" in expanded
        assert "portfolio" in expanded
    
    def test_expand_with_empty_context(self):
        """Test expansion with no context"""
        prompt = "create an image"
        
        expanded = expand_with_context(prompt, None)
        assert expanded == prompt
        
        expanded = expand_with_context(prompt, {})
        assert expanded == prompt


class TestRefinerVariety:
    """Test variety and diversity of refinements"""
    
    def test_variants_are_different(self):
        """Test that generated variants are different from each other"""
        prompt = "sunset photo"
        analysis = analyze_prompt(prompt)
        
        variants = refine_prompt(prompt, analysis, num_variants=3)
        
        # All variants should be unique
        assert len(set(variants)) == len(variants)
    
    def test_variants_preserve_intent(self):
        """Test that variants preserve original intent"""
        prompt = "write about artificial intelligence"
        analysis = analyze_prompt(prompt)
        
        variants = refine_prompt(prompt, analysis, num_variants=3)
        
        # All variants should mention AI or related concepts
        for variant in variants:
            assert any(keyword in variant.lower() 
                      for keyword in ["artificial intelligence", "ai", "write", "intelligence"])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
