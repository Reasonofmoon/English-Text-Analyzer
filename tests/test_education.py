"""Tests for education module."""

import asyncio
import unittest
from unittest.mock import patch, MagicMock
from datetime import datetime

from langextract import data
from langextract.plugins.education.education import (
    EduExtractCore,
    AdaptiveLearningRecommender,
    LearningAnalytics,
    LearningInsight,
    LearningStyle,
    CognitiveLevel,
    analyze_student_learning,
)


class TestEduExtractCore(unittest.TestCase):
    """Test cases for EduExtractCore."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.edu_extract = EduExtractCore(api_key="test_key")
    
    def test_initialization(self):
        """Test proper initialization."""
        self.assertEqual(self.edu_extract.api_key, "test_key")
        self.assertEqual(self.edu_extract.model_id, "gemini-2.5-flash")
        self.assertIsInstance(self.edu_extract.learning_history, list)
        self.assertIsInstance(self.edu_extract.student_profiles, dict)
    
    @patch('langextract.plugins.education.education.extract')
    async def test_analyze_learning_materials(self, mock_extract):
        """Test learning materials analysis."""
        # Mock the extract function
        mock_result = data.AnnotatedDocument(
            document_id="test_doc",
            text="Sample learning text",
            extractions=[
                data.Extraction(
                    extraction_class="concept_understanding",
                    extraction_text="mathematics",
                    attributes={
                        "understanding_level": "0.8",
                        "cognitive_level": "apply",
                        "confidence": "0.7"
                    }
                )
            ]
        )
        mock_extract.return_value = mock_result
        
        # Test analysis
        materials = ["I understand basic algebra concepts well."]
        insights = await self.edu_extract.analyze_learning_materials(
            materials=materials,
            student_id="test_student"
        )
        
        # Verify results
        self.assertIsInstance(insights, list)
        self.assertTrue(len(insights) > 0)
        self.assertIsInstance(insights[0], LearningInsight)
    
    def test_student_profile_update(self):
        """Test student profile updates."""
        student_id = "test_student"
        insights = [
            LearningInsight(
                concept="algebra",
                understanding_level=0.8,
                difficulty_areas=["word_problems"],
                learning_style_indicators=[LearningStyle.VISUAL],
                cognitive_level=CognitiveLevel.APPLY,
                confidence=0.7,
                source_text="test text",
                timestamp=datetime.now(),
                improvement_suggestions=["more practice"]
            )
        ]
        
        # Update profile
        self.edu_extract._update_student_profile(student_id, insights)
        
        # Verify profile creation
        self.assertIn(student_id, self.edu_extract.student_profiles)
        profile = self.edu_extract.student_profiles[student_id]
        self.assertEqual(profile["total_sessions"], 1)
        self.assertIn("visual", profile["learning_styles"])


class TestAdaptiveLearningRecommender(unittest.TestCase):
    """Test cases for AdaptiveLearningRecommender."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.edu_extract = EduExtractCore(api_key="test_key")
        self.recommender = AdaptiveLearningRecommender(self.edu_extract)
    
    @patch('langextract.plugins.education.education.extract')
    async def test_generate_recommendations(self, mock_extract):
        """Test recommendation generation."""
        # Mock extract result
        mock_result = data.AnnotatedDocument(
            document_id="test_doc",
            extractions=[
                data.Extraction(
                    extraction_class="next_concepts",
                    extraction_text="advanced algebra, graphing functions",
                    attributes={"priority": "high"}
                )
            ]
        )
        mock_extract.return_value = mock_result
        
        # Generate recommendations
        recommendations = await self.recommender.generate_personalized_recommendations(
            student_id="test_student",
            current_topic="algebra",
            performance_data={"average_score": 0.8}
        )
        
        # Verify results
        self.assertIsInstance(recommendations.next_concepts, list)
        self.assertIsInstance(recommendations.learning_methods, list)
        self.assertIsInstance(recommendations.estimated_time, int)


class TestLearningAnalytics(unittest.TestCase):
    """Test cases for LearningAnalytics."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.edu_extract = EduExtractCore(api_key="test_key")
        self.analytics = LearningAnalytics(self.edu_extract)
    
    def test_understanding_trend_calculation(self):
        """Test understanding trend calculation."""
        insights = [
            LearningInsight(
                concept="test",
                understanding_level=0.5,
                difficulty_areas=[],
                learning_style_indicators=[],
                cognitive_level=CognitiveLevel.UNDERSTAND,
                confidence=0.6,
                source_text="text1",
                timestamp=datetime.now(),
                improvement_suggestions=[]
            ),
            LearningInsight(
                concept="test",
                understanding_level=0.7,
                difficulty_areas=[],
                learning_style_indicators=[],
                cognitive_level=CognitiveLevel.APPLY,
                confidence=0.8,
                source_text="text2",
                timestamp=datetime.now(),
                improvement_suggestions=[]
            )
        ]
        
        trend = self.analytics._calculate_understanding_trend(insights)
        
        self.assertIn("trend", trend)
        self.assertIn("slope", trend)
        self.assertEqual(trend["trend"], "improving")


class TestConvenienceFunction(unittest.TestCase):
    """Test cases for convenience functions."""
    
    @patch('langextract.plugins.education.education.EduExtractCore')
    @patch('langextract.plugins.education.education.AdaptiveLearningRecommender')
    async def test_analyze_student_learning(self, mock_recommender_class, mock_core_class):
        """Test the convenience function."""
        # Mock the classes
        mock_core = MagicMock()
        mock_core.analyze_learning_materials.return_value = []
        mock_core.get_student_profile.return_value = {}
        mock_core_class.return_value = mock_core
        
        mock_recommender = MagicMock()
        mock_recommender.generate_personalized_recommendations.return_value = MagicMock()
        mock_recommender_class.return_value = mock_recommender
        
        # Test the function
        result = await analyze_student_learning(
            student_materials=["test material"],
            student_id="test_student",
            api_key="test_key",
            generate_recommendations=False
        )
        
        # Verify results
        self.assertIn("student_id", result)
        self.assertIn("insights", result)
        self.assertIn("student_profile", result)


if __name__ == "__main__":
    # Run async tests
    unittest.main()
