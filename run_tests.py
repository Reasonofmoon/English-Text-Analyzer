#!/usr/bin/env python3
"""Comprehensive test runner for English Text Analyzer."""

import subprocess
import sys
import time
from pathlib import Path


def run_command(command, description):
    """Run a command and report results."""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print('='*60)
    
    start_time = time.time()
    
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            capture_output=True, 
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        elapsed = time.time() - start_time
        
        if result.returncode == 0:
            print(f"✅ SUCCESS ({elapsed:.2f}s)")
            if result.stdout:
                print("STDOUT:")
                print(result.stdout)
        else:
            print(f"❌ FAILED ({elapsed:.2f}s)")
            print("STDOUT:")
            print(result.stdout)
            print("STDERR:")
            print(result.stderr)
        
        return result.returncode == 0
        
    except subprocess.TimeoutExpired:
        print(f"⏰ TIMEOUT after 5 minutes")
        return False
    except Exception as e:
        print(f"💥 ERROR: {e}")
        return False


def main():
    """Run comprehensive tests."""
    print("🚀 Starting comprehensive test suite for English Text Analyzer")
    
    # Change to project directory
    project_root = Path(__file__).parent
    print(f"Project root: {project_root}")
    
    tests = [
        # Basic structure tests
        ("python -m pytest english_text_analyzer/tests/test_basic_structure.py -v", 
         "Basic Structure Tests"),
        
        # Core functionality tests
        ("python -m pytest english_text_analyzer/tests/test_complexity_analyzer.py::TestComplexityAnalyzer::test_initialization -v", 
         "ComplexityAnalyzer Initialization"),
        
        ("python -m pytest english_text_analyzer/tests/test_complexity_analyzer.py::TestComplexityAnalyzer::test_calculate_readability_scores_simple -v", 
         "Readability Calculation"),
        
        ("python -m pytest english_text_analyzer/tests/test_complexity_analyzer.py::TestComplexityAnalyzer::test_estimate_cefr_level -v", 
         "CEFR Level Estimation"),
        
        # Data models tests
        ("python -m pytest english_text_analyzer/tests/test_models_results.py::TestVocabularyResult -v", 
         "Vocabulary Result Model"),
        
        ("python -m pytest english_text_analyzer/tests/test_models_results.py::TestComplexityResult -v", 
         "Complexity Result Model"),
        
        ("python -m pytest english_text_analyzer/tests/test_models_results.py::TestAnalysisResults::test_initialization -v", 
         "Analysis Results Initialization"),
        
        ("python -m pytest english_text_analyzer/tests/test_models_results.py::TestAnalysisResults::test_calculate_text_statistics -v", 
         "Text Statistics Calculation"),
        
        # Batch processing tests
        ("python -m pytest english_text_analyzer/tests/test_batch_processor.py::TestBatchItem -v", 
         "Batch Item Model"),
        
        ("python -m pytest english_text_analyzer/tests/test_batch_processor.py::TestBatchProgress -v", 
         "Batch Progress Tracking"),
        
        ("python -m pytest english_text_analyzer/tests/test_batch_processor.py::TestBatchResults -v", 
         "Batch Results Model"),
        
        # Configuration tests
        ("python -m pytest english_text_analyzer/tests/test_config_manager.py::TestConfigManager::test_initialization -v", 
         "Configuration Manager Initialization"),
        
        ("python -m pytest english_text_analyzer/tests/test_config_manager.py::TestConfigManager::test_parse_env_value -v", 
         "Environment Variable Parsing"),
        
        # CLI tests
        ("python -m pytest english_text_analyzer/tests/test_cli.py::TestCLI::test_create_cli -v", 
         "CLI Parser Creation"),
        
        ("python -m pytest english_text_analyzer/tests/test_cli.py::TestCLI::test_cli_help -v", 
         "CLI Help Generation"),
        
        # Report generation tests
        ("python -m pytest english_text_analyzer/tests/test_reports.py::TestHTMLReportGenerator::test_initialization -v", 
         "HTML Report Generator"),
        
        ("python -m pytest english_text_analyzer/tests/test_reports.py::TestJSONExporter::test_initialization -v", 
         "JSON Exporter"),
        
        ("python -m pytest english_text_analyzer/tests/test_reports.py::TestReportCustomizer::test_initialization -v", 
         "Report Customizer"),
    ]
    
    # Run tests
    passed = 0
    failed = 0
    
    for command, description in tests:
        success = run_command(command, description)
        if success:
            passed += 1
        else:
            failed += 1
    
    # Summary
    print(f"\n{'='*60}")
    print("TEST SUMMARY")
    print('='*60)
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📊 Total: {passed + failed}")
    
    if failed == 0:
        print("\n🎉 ALL TESTS PASSED! 🎉")
        return 0
    else:
        print(f"\n⚠️  {failed} tests failed. See details above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())