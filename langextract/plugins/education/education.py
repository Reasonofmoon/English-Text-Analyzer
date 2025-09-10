# education.py

"""Education-specific extensions for LangExtract.

This module provides specialized functionality for educational text analysis,
including learning style detection, concept understanding assessment, and
personalized learning recommendations.
"""

from __future__ import annotations

import asyncio
import dataclasses
import enum
import json
import logging
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Sequence
import numpy as np
import pandas as pd

from langextract import data, extract


class LearningStyle(enum.Enum):
    """Enumeration of learning styles."""
    VISUAL = "visual"
    AUDITORY = "auditory"
    KINESTHETIC = "kinesthetic"
    READING_WRITING = "reading_writing"
    LOGICAL = "logical"
    SOCIAL = "social"
    SOLITARY = "solitary"


class CognitiveLevel(enum.Enum):
    """Bloom's taxonomy cognitive levels."""
    REMEMBER = "remember"
    UNDERSTAND = "understand"
    APPLY = "apply"
    ANALYZE = "analyze"
    EVALUATE = "evaluate"
    CREATE = "create"


class DifficultyLevel(enum.Enum):
    """Learning difficulty levels."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


@dataclasses.dataclass
class LearningInsight:
    """Represents insights about a learner's understanding and patterns."""
    
    concept: str
    understanding_level: float  # 0.0 - 1.0
    difficulty_areas: List[str]
    learning_style_indicators: List[LearningStyle]
    cognitive_level: CognitiveLevel
    confidence: float
    source_text: str
    timestamp: datetime
    improvement_suggestions: List[str]
    emotional_state: Optional[str] = None
    motivation_level: Optional[float] = None
    metacognitive_awareness: Optional[float] = None


@dataclasses.dataclass
class LearningRecommendation:
    """Personalized learning recommendations."""
    
    next_concepts: List[str]
    learning_methods: List[str]
    estimated_time: int  # minutes
    difficulty_adjustment: str
    resources: List[str]
    practice_exercises: List[str]
    assessment_suggestions: List[str]


class EduExtractCore:
    """Core educational text analysis engine using LangExtract."""
    
    def __init__(self, api_key: Optional[str] = None, model_id: str = "gemini-2.5-flash"):
        """Initialize the educational analysis engine.
        
        Args:
            api_key: API key for the language model
            model_id: Model identifier to use
        """
        self.api_key = api_key
        self.model_id = model_id
        self.learning_history: List[LearningInsight] = []
        self.student_profiles: Dict[str, Dict[str, Any]] = {}
        
        # Advanced learning analysis prompt
        self.learning_prompt = """
        Analyze the following student learning material for educational insights:
        
        Extract the following information with high precision:
        1. Concept Understanding: Level of comprehension (0-100%) for each concept mentioned
        2. Learning Style Indicators: Evidence of visual, auditory, kinesthetic, reading/writing preferences
        3. Cognitive Level: Current Bloom's taxonomy level (remember, understand, apply, analyze, evaluate, create)
        4. Difficulty Patterns: Specific areas where the student struggles
        5. Strengths: Areas where the student excels
        6. Learning Speed: Pace of concept acquisition
        7. Motivation Indicators: Internal/external motivation signals
        8. Metacognitive Awareness: Self-awareness of learning process
        9. Emotional Learning State: Anxiety, confidence, frustration, excitement
        10. Social Learning Preferences: Individual vs collaborative preferences
        
        For each extracted insight, provide:
        - Specific text evidence supporting the conclusion
        - Confidence level (0-100%)
        - Actionable improvement suggestions
        - Predicted next learning steps
        
        Focus on extracting precise, evidence-based insights that can guide personalized learning.
        """
        
        # High-quality pedagogical examples
        self.pedagogical_examples = [
            data.ExampleData(
                text="""
                I'm really struggling with calculus derivatives. When the teacher 
                explained it with graphs and visual examples, I started to understand 
                the concept better. But when I try to solve complex problems with 
                multiple functions, I get lost. I think I need more step-by-step 
                practice with visual aids. Maybe if I could see the function 
                transforming as I apply the derivative rules?
                """,
                extractions=[
                    data.Extraction(
                        extraction_class="concept_understanding",
                        extraction_text="calculus derivatives",
                        attributes={
                            "understanding_level": "0.4",
                            "cognitive_level": "understand",
                            "confidence": "0.7",
                            "difficulty_type": "application"
                        }
                    ),
                    data.Extraction(
                        extraction_class="learning_style",
                        extraction_text="graphs and visual examples, I started to understand",
                        attributes={
                            "style": "visual",
                            "effectiveness": "high",
                            "preference_strength": "0.9"
                        }
                    ),
                    data.Extraction(
                        extraction_class="difficulty_area",
                        extraction_text="complex problems with multiple functions, I get lost",
                        attributes={
                            "difficulty_type": "complex_application",
                            "severity": "high",
                            "specific_area": "multi_function_derivatives"
                        }
                    ),
                    data.Extraction(
                        extraction_class="learning_strategy",
                        extraction_text="step-by-step practice with visual aids",
                        attributes={
                            "strategy_type": "scaffolded_visual",
                            "self_awareness": "high",
                            "effectiveness_prediction": "high"
                        }
                    ),
                    data.Extraction(
                        extraction_class="metacognitive_insight",
                        extraction_text="Maybe if I could see the function transforming",
                        attributes={
                            "metacognitive_level": "high",
                            "strategic_thinking": "0.8",
                            "self_regulation": "planning"
                        }
                    )
                ]
            ),
            data.ExampleData(
                text="""
                Our group project on machine learning algorithms went really well! 
                I was able to explain the mathematical concepts to my teammates, 
                and they helped me understand the practical applications. Sarah's 
                coding skills complemented my theoretical knowledge perfectly. 
                I think I learn best when I can teach others and see how concepts 
                apply in real projects. Next time, I want to take on more of the 
                implementation challenges myself.
                """,
                extractions=[
                    data.Extraction(
                        extraction_class="learning_style",
                        extraction_text="I was able to explain the mathematical concepts to my teammates",
                        attributes={
                            "style": "social",
                            "role": "teacher",
                            "effectiveness": "high",
                            "confidence_building": "0.9"
                        }
                    ),
                    data.Extraction(
                        extraction_class="collaborative_learning",
                        extraction_text="they helped me understand the practical applications",
                        attributes={
                            "collaboration_type": "peer_learning",
                            "benefit": "application_understanding",
                            "reciprocal": "true"
                        }
                    ),
                    data.Extraction(
                        extraction_class="strength_area",
                        extraction_text="mathematical concepts",
                        attributes={
                            "strength_type": "theoretical_knowledge",
                            "confidence": "0.9",
                            "teaching_ability": "high"
                        }
                    ),
                    data.Extraction(
                        extraction_class="growth_mindset",
                        extraction_text="Next time, I want to take on more of the implementation challenges",
                        attributes={
                            "growth_indicator": "challenge_seeking",
                            "self_direction": "high",
                            "goal_setting": "specific"
                        }
                    )
                ]
            )
        ]

    async def analyze_learning_materials(
        self,
        materials: List[str],
        student_id: str,
        context: Optional[Dict[str, Any]] = None
    ) -> List[LearningInsight]:
        """Analyze learning materials to extract educational insights.
        
        Args:
            materials: List of learning materials (text)
            student_id: Unique identifier for the student
            context: Additional context about the learning situation
            
        Returns:
            List of learning insights extracted from the materials
        """
        try:
            # Combine materials for analysis
            combined_text = "\n\n--- LEARNING MATERIAL SEPARATOR ---\n\n".join(materials)
            
            # Use LangExtract for analysis
            result = extract(
                text_or_documents=combined_text,
                prompt_description=self.learning_prompt,
                examples=self.pedagogical_examples,
                model_id=self.model_id,
                api_key=self.api_key,
                extraction_passes=3,  # Multiple passes for higher accuracy
                max_workers=10,
                max_char_buffer=2000,
                temperature=0.3  # Lower temperature for more consistent analysis
            )
            
            # Convert results to LearningInsight objects
            insights = self._convert_to_insights(result, student_id, context or {})
            
            # Update learning history
            self.learning_history.extend(insights)
            
            # Update student profile
            self._update_student_profile(student_id, insights)
            
            return insights
            
        except Exception as e:
            logging.error(f"Error analyzing learning materials: {str(e)}")
            return []

    def _convert_to_insights(
        self,
        extraction_result: data.AnnotatedDocument,
        student_id: str,
        context: Dict[str, Any]
    ) -> List[LearningInsight]:
        """Convert LangExtract results to LearningInsight objects."""
        
        insights = []
        
        if not extraction_result.extractions:
            return insights
            
        for extraction in extraction_result.extractions:
            try:
                # Parse attributes safely
                attrs = extraction.attributes or {}
                
                # Extract learning styles
                learning_styles = []
                style_mapping = {
                    "visual": LearningStyle.VISUAL,
                    "auditory": LearningStyle.AUDITORY,
                    "kinesthetic": LearningStyle.KINESTHETIC,
                    "reading_writing": LearningStyle.READING_WRITING,
                    "logical": LearningStyle.LOGICAL,
                    "social": LearningStyle.SOCIAL,
                    "solitary": LearningStyle.SOLITARY
                }
                
                style = attrs.get("style", "").lower()
                if style in style_mapping:
                    learning_styles.append(style_mapping[style])
                
                # Parse cognitive level
                cognitive_level_str = attrs.get("cognitive_level", "understand").lower()
                try:
                    cognitive_level = CognitiveLevel(cognitive_level_str)
                except ValueError:
                    cognitive_level = CognitiveLevel.UNDERSTAND
                
                # Create insight
                insight = LearningInsight(
                    concept=attrs.get("concept", extraction.extraction_class),
                    understanding_level=float(attrs.get("understanding_level", "0.5")),
                    difficulty_areas=self._parse_list_attribute(attrs.get("difficulty_areas", [])),
                    learning_style_indicators=learning_styles,
                    cognitive_level=cognitive_level,
                    confidence=float(attrs.get("confidence", "0.5")),
                    source_text=extraction.extraction_text,
                    timestamp=datetime.now(),
                    improvement_suggestions=self._parse_list_attribute(attrs.get("suggestions", [])),
                    emotional_state=attrs.get("emotional_state"),
                    motivation_level=self._safe_float_parse(attrs.get("motivation_level")),
                    metacognitive_awareness=self._safe_float_parse(attrs.get("metacognitive_awareness"))
                )
                
                insights.append(insight)
                
            except Exception as e:
                logging.warning(f"Error converting extraction to insight: {str(e)}")
                continue
        
        return insights

    def _parse_list_attribute(self, attr: Any) -> List[str]:
        """Safely parse list attributes."""
        if isinstance(attr, list):
            return [str(item) for item in attr]
        elif isinstance(attr, str):
            return [attr] if attr else []
        else:
            return []

    def _safe_float_parse(self, value: Any) -> Optional[float]:
        """Safely parse float values."""
        try:
            return float(value) if value is not None else None
        except (ValueError, TypeError):
            return None

    def _update_student_profile(self, student_id: str, insights: List[LearningInsight]):
        """Update the student's learning profile with new insights."""
        
        if student_id not in self.student_profiles:
            self.student_profiles[student_id] = {
                "learning_styles": {},
                "cognitive_levels": {},
                "understanding_levels": {},
                "difficulty_patterns": {},
                "strength_areas": [],
                "last_updated": datetime.now(),
                "total_sessions": 0
            }
        
        profile = self.student_profiles[student_id]
        profile["total_sessions"] += 1
        profile["last_updated"] = datetime.now()
        
        # Aggregate learning style preferences
        for insight in insights:
            for style in insight.learning_style_indicators:
                style_key = style.value
                if style_key not in profile["learning_styles"]:
                    profile["learning_styles"][style_key] = 0
                profile["learning_styles"][style_key] += 1
        
        # Track cognitive level progression
        for insight in insights:
            level_key = insight.cognitive_level.value
            if level_key not in profile["cognitive_levels"]:
                profile["cognitive_levels"][level_key] = []
            profile["cognitive_levels"][level_key].append(insight.understanding_level)
        
        # Track difficulty patterns
        for insight in insights:
            for difficulty in insight.difficulty_areas:
                if difficulty not in profile["difficulty_patterns"]:
                    profile["difficulty_patterns"][difficulty] = 0
                profile["difficulty_patterns"][difficulty] += 1

    def get_student_profile(self, student_id: str) -> Dict[str, Any]:
        """Get comprehensive student learning profile."""
        return self.student_profiles.get(student_id, {})

    def get_learning_history(self, student_id: str, days: int = 30) -> List[LearningInsight]:
        """Get recent learning history for a student."""
        cutoff_date = datetime.now() - timedelta(days=days)
        return [
            insight for insight in self.learning_history
            if insight.timestamp >= cutoff_date
        ]


class AdaptiveLearningRecommender:
    """Generates personalized learning recommendations based on insights."""
    
    def __init__(self, edu_extract: EduExtractCore):
        self.edu_extract = edu_extract
        self.recommendation_cache: Dict[str, LearningRecommendation] = {}
        
        # Recommendation generation prompt
        self.recommendation_prompt = """
        Based on the student's learning profile and recent performance, generate personalized recommendations:
        
        Student Profile: {profile}
        Current Topic: {topic}
        Performance Data: {performance}
        
        Generate specific recommendations for:
        1. Next Learning Steps: Specific concepts to learn next, in optimal order
        2. Learning Methods: Techniques matching the student's learning style
        3. Time Estimation: Realistic time needed for each recommendation
        4. Difficulty Adjustment: How to adjust content difficulty appropriately
        5. Resources: Specific materials, tools, or content types
        6. Practice Exercises: Targeted exercises for skill building
        7. Assessment Methods: Ways to measure progress effectively
        
        Ensure recommendations are:
        - Specific and actionable
        - Aligned with learning style preferences
        - Appropriately challenging (not too easy or hard)
        - Motivating and engaging
        - Based on evidence from the learning profile
        """

    async def generate_personalized_recommendations(
        self,
        student_id: str,
        current_topic: str,
        performance_data: Dict[str, float]
    ) -> LearningRecommendation:
        """Generate personalized learning recommendations."""
        
        try:
            # Get student profile
            profile = self.edu_extract.get_student_profile(student_id)
            recent_insights = self.edu_extract.get_learning_history(student_id, days=7)
            
            # Create context for recommendation
            context_text = f"""
            Student Learning Profile:
            - Learning Style Preferences: {profile.get('learning_styles', {})}
            - Cognitive Level Distribution: {profile.get('cognitive_levels', {})}
            - Difficulty Patterns: {profile.get('difficulty_patterns', {})}
            - Total Learning Sessions: {profile.get('total_sessions', 0)}
            
            Recent Learning Insights:
            {self._format_insights_for_context(recent_insights)}
            
            Current Performance:
            {json.dumps(performance_data, indent=2)}
            
            Current Topic: {current_topic}
            """
            
            # Generate recommendations using LangExtract
            recommendation_examples = [
                data.ExampleData(
                    text="Student shows visual learning preference with difficulty in abstract math concepts",
                    extractions=[
                        data.Extraction(
                            extraction_class="next_concepts",
                            extraction_text="geometric visualization of functions, graphical derivatives",
                            attributes={
                                "priority": "high",
                                "sequence": "1,2",
                                "prerequisite": "basic_functions"
                            }
                        ),
                        data.Extraction(
                            extraction_class="learning_methods",
                            extraction_text="interactive graphing tools, visual animations, step-by-step diagrams",
                            attributes={
                                "style_match": "visual",
                                "effectiveness": "high"
                            }
                        ),
                        data.Extraction(
                            extraction_class="estimated_time",
                            extraction_text="45 minutes per concept",
                            attributes={
                                "unit": "minutes",
                                "confidence": "0.8"
                            }
                        )
                    ]
                )
            ]
            
            result = extract(
                text_or_documents=context_text,
                prompt_description=self.recommendation_prompt.format(
                    profile=json.dumps(profile, indent=2),
                    topic=current_topic,
                    performance=json.dumps(performance_data, indent=2)
                ),
                examples=recommendation_examples,
                model_id=self.edu_extract.model_id,
                api_key=self.edu_extract.api_key,
                temperature=0.4
            )
            
            # Convert to LearningRecommendation
            recommendation = self._convert_to_recommendation(result)
            
            # Cache the recommendation
            self.recommendation_cache[student_id] = recommendation
            
            return recommendation
            
        except Exception as e:
            logging.error(f"Error generating recommendations: {str(e)}")
            return self._get_default_recommendation()

    def _format_insights_for_context(self, insights: List[LearningInsight]) -> str:
        """Format insights for context generation."""
        if not insights:
            return "No recent learning insights available."
        
        formatted = []
        for insight in insights[-5:]:  # Last 5 insights
            formatted.append(f"- {insight.concept}: {insight.understanding_level:.1%} understanding, "
                           f"Cognitive level: {insight.cognitive_level.value}")
        
        return "\n".join(formatted)

    def _convert_to_recommendation(self, result: data.AnnotatedDocument) -> LearningRecommendation:
        """Convert LangExtract result to LearningRecommendation."""
        
        # Default values
        next_concepts = []
        learning_methods = []
        estimated_time = 30
        difficulty_adjustment = "maintain current level"
        resources = []
        practice_exercises = []
        assessment_suggestions = []
        
        if result.extractions:
            for extraction in result.extractions:
                attrs = extraction.attributes or {}
                
                if extraction.extraction_class == "next_concepts":
                    next_concepts = extraction.extraction_text.split(", ")
                elif extraction.extraction_class == "learning_methods":
                    learning_methods = extraction.extraction_text.split(", ")
                elif extraction.extraction_class == "estimated_time":
                    try:
                        estimated_time = int(attrs.get("time", "30"))
                    except ValueError:
                        estimated_time = 30
                elif extraction.extraction_class == "difficulty_adjustment":
                    difficulty_adjustment = extraction.extraction_text
                elif extraction.extraction_class == "resources":
                    resources = extraction.extraction_text.split(", ")
                elif extraction.extraction_class == "practice_exercises":
                    practice_exercises = extraction.extraction_text.split(", ")
                elif extraction.extraction_class == "assessment_suggestions":
                    assessment_suggestions = extraction.extraction_text.split(", ")
        
        return LearningRecommendation(
            next_concepts=next_concepts,
            learning_methods=learning_methods,
            estimated_time=estimated_time,
            difficulty_adjustment=difficulty_adjustment,
            resources=resources,
            practice_exercises=practice_exercises,
            assessment_suggestions=assessment_suggestions
        )

    def _get_default_recommendation(self) -> LearningRecommendation:
        """Provide default recommendation when generation fails."""
        return LearningRecommendation(
            next_concepts=["Review fundamentals", "Practice basic concepts"],
            learning_methods=["Step-by-step practice", "Interactive exercises"],
            estimated_time=30,
            difficulty_adjustment="Start with basics and gradually increase",
            resources=["Practice worksheets", "Online tutorials"],
            practice_exercises=["Guided examples", "Self-paced problems"],
            assessment_suggestions=["Regular quizzes", "Progress tracking"]
        )


class LearningAnalytics:
    """Advanced analytics for learning progress and patterns."""
    
    def __init__(self, edu_extract: EduExtractCore):
        self.edu_extract = edu_extract

    def generate_progress_report(self, student_id: str, period_days: int = 30) -> Dict[str, Any]:
        """Generate comprehensive progress report."""
        
        insights = self.edu_extract.get_learning_history(student_id, period_days)
        profile = self.edu_extract.get_student_profile(student_id)
        
        if not insights:
            return {"error": "No learning data available for this period"}
        
        # Calculate progress metrics
        understanding_trend = self._calculate_understanding_trend(insights)
        learning_velocity = self._calculate_learning_velocity(insights)
        concept_mastery = self._analyze_concept_mastery(insights)
        learning_style_analysis = self._analyze_learning_styles(profile)
        
        return {
            "student_id": student_id,
            "analysis_period": f"{period_days} days",
            "total_sessions": len(insights),
            "understanding_trend": understanding_trend,
            "learning_velocity": learning_velocity,
            "concept_mastery": concept_mastery,
            "learning_style_analysis": learning_style_analysis,
            "recommendations": self._generate_analytics_recommendations(insights, profile),
            "generated_at": datetime.now().isoformat()
        }

    def _calculate_understanding_trend(self, insights: List[LearningInsight]) -> Dict[str, Any]:
        """Calculate trend in understanding over time."""
        if len(insights) < 2:
            return {"trend": "insufficient_data"}
        
        # Sort by timestamp
        sorted_insights = sorted(insights, key=lambda x: x.timestamp)
        understanding_levels = [insight.understanding_level for insight in sorted_insights]
        
        # Calculate linear trend
        x = np.arange(len(understanding_levels))
        coeffs = np.polyfit(x, understanding_levels, 1)
        trend_slope = coeffs[0]
        
        trend_direction = "improving" if trend_slope > 0.01 else "declining" if trend_slope < -0.01 else "stable"
        
        return {
            "trend": trend_direction,
            "slope": float(trend_slope),
            "average_understanding": float(np.mean(understanding_levels)),
            "latest_understanding": float(understanding_levels[-1]),
            "improvement_rate": float(trend_slope * 100)  # percentage points per session
        }

    def _calculate_learning_velocity(self, insights: List[LearningInsight]) -> Dict[str, Any]:
        """Calculate learning velocity metrics."""
        if len(insights) < 2:
            return {"velocity": 0.0}
        
        # Sort by timestamp
        sorted_insights = sorted(insights, key=lambda x: x.timestamp)
        
        # Calculate time differences and understanding changes
        velocities = []
        for i in range(1, len(sorted_insights)):
            time_diff = (sorted_insights[i].timestamp - sorted_insights[i-1].timestamp).total_seconds() / 3600  # hours
            understanding_diff = sorted_insights[i].understanding_level - sorted_insights[i-1].understanding_level
            
            if time_diff > 0:
                velocity = understanding_diff / time_diff  # understanding change per hour
                velocities.append(velocity)
        
        if not velocities:
            return {"velocity": 0.0}
        
        avg_velocity = np.mean(velocities)
        
        return {
            "velocity": float(avg_velocity),
            "velocity_description": self._describe_velocity(avg_velocity),
            "consistency": float(1 - np.std(velocities)) if len(velocities) > 1 else 1.0
        }

    def _describe_velocity(self, velocity: float) -> str:
        """Provide human-readable description of learning velocity."""
        if velocity > 0.1:
            return "Very fast learner"
        elif velocity > 0.05:
            return "Fast learner"
        elif velocity > 0.01:
            return "Moderate pace"
        elif velocity > -0.01:
            return "Steady progress"
        else:
            return "Needs support"

    def _analyze_concept_mastery(self, insights: List[LearningInsight]) -> Dict[str, Any]:
        """Analyze mastery levels across different concepts."""
        concept_data = {}
        
        for insight in insights:
            concept = insight.concept
            if concept not in concept_data:
                concept_data[concept] = {
                    "understanding_levels": [],
                    "cognitive_levels": [],
                    "difficulties": []
                }
            
            concept_data[concept]["understanding_levels"].append(insight.understanding_level)
            concept_data[concept]["cognitive_levels"].append(insight.cognitive_level.value)
            concept_data[concept]["difficulties"].extend(insight.difficulty_areas)
        
        # Calculate mastery for each concept
        mastery_analysis = {}
        for concept, data in concept_data.items():
            avg_understanding = np.mean(data["understanding_levels"])
            latest_understanding = data["understanding_levels"][-1]
            
            # Determine mastery level
            if latest_understanding >= 0.8:
                mastery_level = "Mastered"
            elif latest_understanding >= 0.6:
                mastery_level = "Proficient"
            elif latest_understanding >= 0.4:
                mastery_level = "Developing"
            else:
                mastery_level = "Needs Work"
            
            mastery_analysis[concept] = {
                "mastery_level": mastery_level,
                "average_understanding": float(avg_understanding),
                "latest_understanding": float(latest_understanding),
                "sessions": len(data["understanding_levels"]),
                "common_difficulties": list(set(data["difficulties"]))
            }
        
        return mastery_analysis

    def _analyze_learning_styles(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze learning style preferences and effectiveness."""
        learning_styles = profile.get("learning_styles", {})
        
        if not learning_styles:
            return {"primary_style": "unknown", "analysis": "Insufficient data"}
        
        # Find primary learning style
        primary_style = max(learning_styles.items(), key=lambda x: x[1])
        
        # Calculate style distribution
        total_instances = sum(learning_styles.values())
        style_percentages = {
            style: (count / total_instances) * 100
            for style, count in learning_styles.items()
        }
        
        return {
            "primary_style": primary_style[0],
            "primary_style_percentage": float(style_percentages[primary_style[0]]),
            "style_distribution": {k: float(v) for k, v in style_percentages.items()},
            "recommendations": self._get_style_recommendations(primary_style[0])
        }

    def _get_style_recommendations(self, primary_style: str) -> List[str]:
        """Get recommendations based on primary learning style."""
        recommendations = {
            "visual": [
                "Use diagrams, charts, and visual aids",
                "Incorporate color coding and highlighting",
                "Watch educational videos and animations"
            ],
            "auditory": [
                "Listen to lectures and podcasts",
                "Discuss concepts with others",
                "Use verbal repetition and mnemonics"
            ],
            "kinesthetic": [
                "Engage in hands-on activities",
                "Use physical models and manipulatives",
                "Take frequent breaks and move around"
            ],
            "reading_writing": [
                "Take detailed notes",
                "Create written summaries",
                "Use lists and written exercises"
            ],
            "logical": [
                "Break down complex problems systematically",
                "Use logical reasoning and patterns",
                "Apply mathematical and scientific approaches"
            ],
            "social": [
                "Study in groups",
                "Teach concepts to others",
                "Participate in collaborative projects"
            ],
            "solitary": [
                "Study in quiet environments",
                "Use self-paced learning materials",
                "Reflect on learning independently"
            ]
        }
        
        return recommendations.get(primary_style, ["Experiment with different learning approaches"])

    def _generate_analytics_recommendations(
        self,
        insights: List[LearningInsight],
        profile: Dict[str, Any]
    ) -> List[str]:
        """Generate recommendations based on analytics."""
        recommendations = []
        
        # Based on understanding trend
        if insights:
            avg_understanding = np.mean([i.understanding_level for i in insights])
            if avg_understanding < 0.5:
                recommendations.append("Focus on fundamental concepts before advancing")
            elif avg_understanding > 0.8:
                recommendations.append("Ready for more challenging material")
        
        # Based on difficulty patterns
        difficulty_patterns = profile.get("difficulty_patterns", {})
        if difficulty_patterns:
            most_common_difficulty = max(difficulty_patterns.items(), key=lambda x: x[1])
            recommendations.append(f"Provide additional support for: {most_common_difficulty[0]}")
        
        # Based on learning styles
        learning_styles = profile.get("learning_styles", {})
        if learning_styles:
            primary_style = max(learning_styles.items(), key=lambda x: x[1])[0]
            recommendations.append(f"Optimize materials for {primary_style} learning style")
        
        return recommendations


# Convenience function for easy integration
async def analyze_student_learning(
    student_materials: List[str],
    student_id: str,
    api_key: Optional[str] = None,
    generate_recommendations: bool = True
) -> Dict[str, Any]:
    """
    Convenience function to analyze student learning materials.
    
    Args:
        student_materials: List of learning materials (text) to analyze
        student_id: Unique identifier for the student
        api_key: API key for the language model
        generate_recommendations: Whether to generate recommendations
        
    Returns:
        Dictionary containing analysis results and recommendations
    """
    # Initialize the system
    edu_extract = EduExtractCore(api_key=api_key)
    
    # Analyze the materials
    insights = await edu_extract.analyze_learning_materials(
        materials=student_materials,
        student_id=student_id
    )
    
    result = {
        "student_id": student_id,
        "analysis_timestamp": datetime.now().isoformat(),
        "insights": [dataclasses.asdict(insight) for insight in insights],
        "student_profile": edu_extract.get_student_profile(student_id)
    }
    
    # Generate recommendations if requested
    if generate_recommendations and insights:
        recommender = AdaptiveLearningRecommender(edu_extract)
        
        # Use first insight's concept as current topic
        current_topic = insights[0].concept if insights else "general"
        
        # Create performance data from insights
        performance_data = {
            "average_understanding": np.mean([i.understanding_level for i in insights]),
            "confidence": np.mean([i.confidence for i in insights]),
            "total_concepts": len(set(i.concept for i in insights))
        }
        
        recommendations = await recommender.generate_personalized_recommendations(
            student_id=student_id,
            current_topic=current_topic,
            performance_data=performance_data
        )
        
        result["recommendations"] = dataclasses.asdict(recommendations)
    
    return result
