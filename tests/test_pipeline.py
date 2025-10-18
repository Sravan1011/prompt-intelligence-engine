"""
Tests for the pipeline module
"""

import pytest
from core.pipeline import process_prompt, process_prompt_detailed, compare_prompts


class TestPipeline:
    """Test cases for pipeline functionality"""
    
    def test_process_prompt_basic(self):
        """Test basic prompt processing"""
        prompt = "create a sunset photo"
        results = process_prompt(prompt, num_variants=3)
        
        assert len(results) == 3
        assert all(isinstance(r, tuple) for r in results)
        assert all(len(r) == 2 for r in results)
        
        # Check scores are between 0 and 1
        for variant, score in results:
            assert 0 <= score <= 1
            assert isinstance(variant, str)
            assert len(variant) > 0
    
    def test_process_prompt_sorting(self):
        """Test that results are sorted by score"""
        prompt = "write a story"
        results = process_prompt(prompt, num_variants=3)
        
        scores = [score for _, score in results]
        assert scores == sorted(scores, reverse=True)
    
    def test_process_prompt_detailed(self):
        """Test detailed prompt processing"""
        prompt = "cat photo"
        result = process_prompt_detailed(prompt, num_variants=3)
        
        assert result["valid"] is True
        assert "original" in result
        assert "variants" in result
        assert "best_variant" in result
        
        # Check original data
        original = result["original"]
        assert "prompt" in original
        assert "score" in original
        assert "analysis" in original
        assert "evaluation" in original
        
        # Check variants
        variants = result["variants"]
        assert len(variants) == 3
        for variant in variants:
            assert "prompt" in variant
            assert "score" in variant
            assert "improvement" in variant
    
    def test_process_prompt_invalid(self):
        """Test processing of invalid prompts"""
        # Empty prompt
        result = process_prompt_detailed("", num_variants=3)
        assert result["valid"] is False
        assert "error" in result
        
        # Too short prompt
        result = process_prompt_detailed("ab", num_variants=3)
        assert result["valid"] is False
    
    def test_compare_prompts(self):
        """Test prompt comparison"""
        prompt1 = "cat"
        prompt2 = "professional photograph of a cat with detailed fur texture"
        
        comparison = compare_prompts(prompt1, prompt2)
        
        assert "prompt1" in comparison
        assert "prompt2" in comparison
        assert "winner" in comparison
        assert "score_difference" in comparison
        
        # Prompt 2 should have higher score
        assert comparison["prompt2"]["score"] > comparison["prompt1"]["score"]
        assert comparison["winner"] == "Prompt 2"
    
    def test_prompt_refinement_improves_score(self):
        """Test that refinement typically improves scores"""
        simple_prompt = "cat"
        result = process_prompt_detailed(simple_prompt, num_variants=3)
        
        if result["valid"]:
            original_score = result["original"]["score"]
            best_variant_score = result["best_variant"]["score"]
            
            # Best variant should generally have equal or better score
            assert best_variant_score >= original_score * 0.9  # Allow 10% variance


class TestPipelineEdgeCases:
    """Test edge cases and error handling"""
    
    def test_very_long_prompt(self):
        """Test handling of very long prompts"""
        long_prompt = "word " * 500  # 500 words
        result = process_prompt_detailed(long_prompt, num_variants=2)
        
        # Should still work or return appropriate error
        assert "valid" in result
    
    def test_special_characters(self):
        """Test prompts with special characters"""
        prompt = "create an image with @#$% symbols and émojis 🎨"
        results = process_prompt(prompt, num_variants=2)
        
        assert len(results) == 2
        assert all(score >= 0 for _, score in results)
    
    def test_different_languages(self):
        """Test prompts with different character sets"""
        prompts = [
            "create an image",  # English
            "créer une image",  # French
            "画像を作成",  # Japanese
        ]
        
        for prompt in prompts:
            results = process_prompt(prompt, num_variants=1)
            assert len(results) == 1
    
    def test_numeric_prompt(self):
        """Test purely numeric prompts"""
        prompt = "123 456 789"
        results = process_prompt(prompt, num_variants=1)
        
        assert len(results) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
