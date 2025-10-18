"""
Tests for the scorer module
"""

import pytest
from core.scorer import score_prompt, get_detailed_scores, compare_prompts


class TestScorer:
    """Test cases for prompt scoring"""
    
    def test_score_prompt_returns_valid_score(self):
        """Test that scorer returns valid scores"""
        prompts = [
            "create a photo",
            "write a detailed article about climate change",
            "cat",
            "Develop a comprehensive Python application with error handling"
        ]
        
        for prompt in prompts:
            score = score_prompt(prompt)
            assert 0 <= score <= 1, f"Score {score} out of range for: {prompt}"
            assert isinstance(score, float)
    
    def test_detailed_prompt_scores_higher(self):
        """Test that detailed prompts score higher than simple ones"""
        simple = "cat"
        detailed = "A professional photograph of a majestic cat with detailed fur texture, natural lighting, high resolution"
        
        score_simple = score_prompt(simple)
        score_detailed = score_prompt(detailed)
        
        assert score_detailed > score_simple
    
    def test_score_with_action_verbs(self):
        """Test that prompts with action verbs score higher"""
        without_action = "a sunset over mountains"
        with_action = "create a sunset over mountains"
        
        score_without = score_prompt(without_action)
        score_with = score_prompt(with_action)
        
        assert score_with >= score_without
    
    def test_score_with_specificity(self):
        """Test that specific prompts score higher"""
        vague = "make something nice"
        specific = "create a detailed high-resolution photograph with professional composition"
        
        score_vague = score_prompt(vague)
        score_specific = score_prompt(specific)
        
        assert score_specific > score_vague
    
    def test_clarity_penalty(self):
        """Test that unclear prompts are penalized"""
        clear = "create a sunset photograph"
        unclear = "create a sunset photograph with ?? something undefined maybe"
        
        score_clear = score_prompt(clear)
        score_unclear = score_prompt(unclear)
        
        assert score_clear > score_unclear
    
    def test_get_detailed_scores(self):
        """Test detailed score breakdown"""
        prompt = "create a professional photograph with high detail"
        
        detailed = get_detailed_scores(prompt)
        
        assert isinstance(detailed, dict)
        assert "length" in detailed
        assert "structure" in detailed
        assert "specificity" in detailed
        assert "clarity" in detailed
        assert "action" in detailed
        
        # Each metric should have score and note
        for metric, (score, note) in detailed.items():
            assert 0 <= score <= 1
            assert isinstance(note, str)
            assert len(note) > 0
    
    def test_compare_prompts_function(self):
        """Test prompt comparison functionality"""
        prompt1 = "cat"
        prompt2 = "professional photograph of a cat"
        
        comparison = compare_prompts(prompt1, prompt2)
        
        assert "winner" in comparison
        assert "score1" in comparison
        assert "score2" in comparison
        assert "difference" in comparison
        assert "key_differences" in comparison
        
        assert comparison["score2"] > comparison["score1"]
        assert comparison["winner"] == "Prompt 2"


class TestScorerEdgeCases:
    """Test edge cases in scoring"""
    
    def test_empty_prompt(self):
        """Test scoring of empty prompt"""
        score = score_prompt("")
        assert score >= 0  # Should not crash
    
    def test_very_short_prompt(self):
        """Test scoring of very short prompts"""
        score = score_prompt("hi")
        assert 0 <= score <= 1
        assert score < 0.5  # Should be penalized for being too short
    
    def test_very_long_prompt(self):
        """Test scoring of very long prompts"""
        long_prompt = "word " * 200
        score = score_prompt(long_prompt)
        assert 0 <= score <= 1
    
    def test_special_characters(self):
        """Test scoring with special characters"""
        prompt = "create @#$% with émojis 🎨"
        score = score_prompt(prompt)
        assert 0 <= score <= 1
    
    def test_only_punctuation(self):
        """Test scoring with only punctuation"""
        score = score_prompt("... !!! ???")
        assert 0 <= score <= 1
        assert score < 0.3  # Should score low
    
    def test_repeated_words(self):
        """Test scoring with repeated words"""
        prompt = "create create create photo photo photo"
        score = score_prompt(prompt)
        assert 0 <= score <= 1


class TestScorerConsistency:
    """Test scoring consistency"""
    
    def test_score_consistency(self):
        """Test that scoring is consistent across multiple calls"""
        prompt = "create a detailed photograph"
        
        scores = [score_prompt(prompt) for _ in range(5)]
        
        # All scores should be identical
        assert all(s == scores[0] for s in scores)
    
    def test_similar_prompts_similar_scores(self):
        """Test that similar prompts get similar scores"""
        prompt1 = "create a sunset photo"
        prompt2 = "create a sunrise photo"
        
        score1 = score_prompt(prompt1)
        score2 = score_prompt(prompt2)
        
        # Scores should be close (within 0.1)
        assert abs(score1 - score2) < 0.1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
