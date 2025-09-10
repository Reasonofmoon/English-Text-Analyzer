#!/usr/bin/env python3
"""Integration test for English Text Analyzer."""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from english_text_analyzer.core.analyzer import EnglishTextAnalyzer
from english_text_analyzer.config.settings import AnalysisConfig
from english_text_analyzer.analyzers.complexity import ComplexityAnalyzer
from english_text_analyzer.reports.html_generator import HTMLReportGenerator
from english_text_analyzer.reports.json_exporter import JSONExporter


def test_complexity_analyzer():
    """Test ComplexityAnalyzer functionality."""
    print("🔍 Testing ComplexityAnalyzer...")
    
    analyzer = ComplexityAnalyzer()
    
    # Test simple text
    simple_text = "The cat sat on the mat. It was warm and sunny."
    print(f"Analyzing: '{simple_text}'")
    
    # Test readability calculation
    scores = analyzer.calculate_readability_scores(simple_text)
    print(f"Readability scores: {scores}")
    
    # Test CEFR estimation
    cefr_level = analyzer.estimate_cefr_level(simple_text)
    print(f"CEFR level: {cefr_level}")
    
    # Test lexical diversity
    diversity = analyzer.analyze_lexical_diversity(simple_text)
    print(f"Lexical diversity: {diversity}")
    
    print("✅ ComplexityAnalyzer test completed successfully!\n")


def test_report_generation():
    """Test report generation functionality."""
    print("📊 Testing Report Generation...")
    
    # Create mock results
    from english_text_analyzer.models.results import AnalysisResults, ComplexityResult
    
    results = AnalysisResults(
        text="This is a sample text for testing the report generation functionality.",
        title="Integration Test Report"
    )
    
    # Add complexity analysis
    complexity_result = ComplexityResult(
        readability_scores={"flesch_kincaid_grade": 8.5, "flesch_reading_ease": 65.2},
        cefr_level="B2",
        sentence_metrics={"avg_sentence_length": 15.2},
        adaptation_recommendations=["Good for intermediate learners"]
    )
    results.complexity_analysis = complexity_result
    
    # Calculate text statistics
    results.calculate_text_statistics()
    
    # Generate summary
    summary = results.generate_summary()
    print(f"Generated summary: {summary.text_level}, complexity: {summary.complexity_score}")
    
    # Test JSON export
    json_exporter = JSONExporter()
    json_output = json_exporter.export_summary_only(results)
    print(f"JSON export length: {len(json_output)} characters")
    
    print("✅ Report generation test completed successfully!\n")


def main():
    """Run integration tests."""
    print("🚀 Starting English Text Analyzer Integration Tests\n")
    
    try:
        test_complexity_analyzer()
        test_report_generation()
        
        print("🎉 All integration tests passed successfully!")
        return 0
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())