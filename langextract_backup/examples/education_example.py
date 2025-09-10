"""
Example usage of LangExtract Education features.

This example demonstrates how to use the educational analysis capabilities
to analyze student learning materials and generate personalized recommendations.
"""

import asyncio
import os
from datetime import datetime

import langextract as lx
from langextract.education import (
    EduExtractCore,
    AdaptiveLearningRecommender,
    LearningAnalytics,
    analyze_student_learning
)


async def main():
    """Demonstrate educational analysis capabilities."""
    
    # Set up API key (make sure to set your actual API key)
    api_key = os.environ.get("LANGEXTRACT_API_KEY")
    if not api_key:
        print("Please set LANGEXTRACT_API_KEY environment variable")
        return
    
    # Sample student learning materials
    student_materials = [
        """
        Today I worked on calculus problems. The derivative concept is starting 
        to make sense when I see it graphically, but I'm still struggling with 
        the chain rule applications. When the teacher drew the function on the 
        board and showed how the slope changes, it clicked! I think I need more 
        visual examples and step-by-step practice.
        """,
        """
        Group study session went well. I was able to explain integration by 
        parts to Sarah, and she helped me understand the geometric interpretation. 
        Teaching others really helps me solidify my own understanding. I feel 
        more confident about the upcoming exam now.
        """,
        """
        Attempted the practice problems on optimization. The setup is challenging - 
        I can identify what needs to be optimized, but translating the word problem 
        into mathematical constraints is difficult. Maybe I need more practice 
        with similar problems and better problem-solving strategies.
        """
    ]
    
    print("🎓 LangExtract Education Analysis Demo")
    print("=" * 50)
    
    # Method 1: Using the convenience function
    print("\n📊 Quick Analysis using convenience function:")
    result = await analyze_student_learning(
        student_materials=student_materials,
        student_id="student_123",
        api_key=api_key,
        generate_recommendations=True
    )
    
    print(f"✅ Analyzed {len(result['insights'])} learning insights")
    print(f"📈 Student Profile: {len(result['student_profile'])} attributes")
    
    if "recommendations" in result:
        rec = result["recommendations"]
        print(f"🎯 Generated {len(rec['next_concepts'])} concept recommendations")
        print(f"⏱️ Estimated learning time: {rec['estimated_time']} minutes")
    
    # Method 2: Using the full system
    print("\n🔬 Detailed Analysis using full system:")
    
    # Initialize the education system
    edu_extract = EduExtractCore(api_key=api_key)
    recommender = AdaptiveLearningRecommender(edu_extract)
    analytics = LearningAnalytics(edu_extract)
    
    # Analyze learning materials
    insights = await edu_extract.analyze_learning_materials(
        materials=student_materials,
        student_id="student_456",
        context={"subject": "calculus", "grade_level": "college"}
    )
    
    print(f"📚 Extracted {len(insights)} detailed insights:")
    for i, insight in enumerate(insights[:3], 1):  # Show first 3
        print(f"  {i}. {insight.concept}: {insight.understanding_level:.1%} understanding")
        print(f"     Cognitive Level: {insight.cognitive_level.value}")
        print(f"     Learning Styles: {[style.value for style in insight.learning_style_indicators]}")
        if insight.improvement_suggestions:
            print(f"     Suggestions: {insight.improvement_suggestions[0]}")
        print()
    
    # Generate personalized recommendations
    performance_data = {
        "quiz_scores": [78, 82, 75, 88],
        "assignment_grades": [85, 79, 92, 86],
        "participation": 90
    }
    
    recommendations = await recommender.generate_personalized_recommendations(
        student_id="student_456",
        current_topic="calculus_optimization",
        performance_data=performance_data
    )
    
    print("🎯 Personalized Recommendations:")
    print(f"   Next Concepts: {', '.join(recommendations.next_concepts[:3])}")
    print(f"   Learning Methods: {', '.join(recommendations.learning_methods[:2])}")
    print(f"   Estimated Time: {recommendations.estimated_time} minutes")
    print(f"   Difficulty: {recommendations.difficulty_adjustment}")
    print()
    
    # Generate progress report
    progress_report = analytics.generate_progress_report("student_456", period_days=30)
    
    if "error" not in progress_report:
        print("📈 Progress Report:")
        print(f"   Total Sessions: {progress_report['total_sessions']}")
        
        trend = progress_report['understanding_trend']
        print(f"   Understanding Trend: {trend['trend']} ({trend['improvement_rate']:.2f}% per session)")
        
        velocity = progress_report['learning_velocity']
        print(f"   Learning Velocity: {velocity['velocity_description']}")
        
        if 'learning_style_analysis' in progress_report:
            style_analysis = progress_report['learning_style_analysis']
            print(f"   Primary Learning Style: {style_analysis['primary_style']} ({style_analysis['primary_style_percentage']:.1f}%)")
        print()
    
    # Demonstrate visualization integration
    print("🎨 Generating Visualization:")
    
    # Create a sample document for visualization
    sample_text = student_materials[0]
    
    # Extract with visualization in mind
    visualization_result = lx.extract(
        text_or_documents=sample_text,
        prompt_description="""
        Extract learning insights for visualization: learning concepts, 
        difficulty indicators, understanding levels, and learning preferences.
        """,
        examples=edu_extract.pedagogical_examples[:1],  # Use one example
        model_id="gemini-2.5-flash",
        api_key=api_key
    )
    
    # Save for visualization
    lx.io.save_annotated_documents(
        [visualization_result],
        output_dir=".",
        output_name="education_analysis.jsonl"
    )
    
    # Generate visualization
    visualization_html = lx.visualize("education_analysis.jsonl")
    
    with open("education_visualization.html", "w", encoding="utf-8") as f:
        f.write(visualization_html)
    
    print("✅ Saved education_visualization.html - open in browser to view!")
    print("\n🎓 Education analysis complete!")


if __name__ == "__main__":
    asyncio.run(main())