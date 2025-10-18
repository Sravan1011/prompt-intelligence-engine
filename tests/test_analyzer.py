"""
Tests for the analyzer module
"""

import pytest
from core.analyzer import analyze_prompt, get_improvement_suggestions


class TestAnalyzer:
    """Test cases for prompt analysis"""
    
    def test_analyze_image_prompt(self):
        """Test analysis of image prompts"""
        prompts = [
            "create a photo of a sunset",
            "render a 3D image",
            "picture of a cat"
        ]
        
        for prompt in prompts:
            analysis = analyze_prompt(prompt)
            assert analysis["modality"] == "image"
    
    def test_analyze_text_prompt(self):
        """Test analysis of text prompts"""
        prompts = [
            "write a story about space",
            "compose an essay on climate change",
            "create an article about technology"
        ]
        
        for prompt in prompts:
            analysis = analyze_prompt(prompt)
            assert analysis["modality"] == "text"
    
    def test_analyze_code_prompt(self):
        """Test analysis of code prompts"""
        prompts = [
            "write a Python function to sort",
            "create a script for data processing",
            "develop code for web scraping"
        ]
        
        for prompt in prompts:
            analysis = analyze_prompt(prompt)
            assert analysis["modality"] == "code"
    
    def test_analyze_tone_formal(self):
        """Test detection of formal tone"""
        prompts = [
            "write a professional report",
            "create an academic paper",
            "compose a formal business letter"
        ]
        
        for prompt in prompts:
            analysis = analyze_prompt(prompt)
            assert analysis["tone"] == "formal"
    
    def test_analyze_tone_creative(self):
        """Test detection of creative tone"""
        prompts = [
            "imagine a fantasy world",
            "create an artistic illustration",
            "dream up a magical story"
        ]
        
        for prompt in prompts:
            analysis = analyze_prompt(prompt)
            assert analysis["tone"] == "creative"
    
    def test_analyze_intent(self):
        """Test intent detection"""
        test_cases = [
            ("create a new design", "creation"),
            ("modify this image", "modification"),
            ("describe the process", "description"),
            ("analyze the data", "analysis")
        ]
        
        for prompt, expected_intent in test_cases:
            analysis = analyze_prompt(prompt)
            assert analysis["intent"] == expected_intent
    
    def test_analyze_complexity(self):
        """Test complexity detection"""
        simple = "cat photo"
        moderate = "create a professional photograph of a cat"
        complex = "create a highly detailed professional photograph of a cat with dramatic lighting and cinematic composition"
        
        assert analyze_prompt(simple)["complexity"] == "simple"
        assert analyze_prompt(moderate)["complexity"] == "moderate"
        assert analyze_prompt(complex)["complexity"] == "complex"
    
    def test_analyze_subject_extraction(self):
        """Test subject extraction"""
        test_cases = [
            ("photo of a sunset", "a sunset"),
            ("write about space exploration", "space exploration"),
            ("image featuring a mountain", "a mountain")
        ]
        
        for prompt, expected_subject in test_cases:
            analysis = analyze_prompt(prompt)
            # Subject should contain the key term
            assert any(word in analysis["subject"] for word in expected_subject.split())
    
    def test_improvement_suggestions_simple_prompt(self):
        """Test suggestions for simple prompts"""
        prompt = "cat"
        analysis = analyze_prompt(prompt)
        suggestions = get_improvement_suggestions(analysis)
        
        assert len(suggestions) > 0
        assert any("detail" in s.lower() for s in suggestions)
    
    def test_improvement_suggestions_complete_prompt(self):
        """Test suggestions for well-formed prompts"""
        prompt = "Create a detailed photorealistic image of a sunset over mountains with dramatic lighting"
        analysis = analyze_prompt(prompt)
        suggestions = get_improvement_suggestions(analysis)
        
        # Should have fewer suggestions for a complete prompt
        assert len(suggestions) <= 2


class TestAnalyzerEdgeCases:
    """Test edge cases in analysis"""
    
    def test_analyze_empty_prompt(self):
        """Test analysis of empty prompt"""
        analysis = analyze_prompt("")
        assert "modality" in analysis
        assert "tone" in analysis
    
    def test_analyze_mixed_modality(self):
        """Test prompt with multiple modalities"""
        prompt = "write code to generate an image"
        analysis = analyze_prompt(prompt)
        # Should detect one primary modality
        assert analysis["modality"] in ["code", "image", "text", "general"]
    
    def test_analyze_ambiguous_prompt(self):
        """Test analysis of ambiguous prompts"""
        prompt = "something interesting"
        analysis = analyze_prompt(prompt)
        assert analysis["modality"] == "general"
        assert analysis["tone"] == "neutral"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
