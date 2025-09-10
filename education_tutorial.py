"""
LangExtract Education Plugin Tutorial
=====================================

This tutorial demonstrates how to use the refactored 'education' plugin.

**Prerequisites:**

1. Install the main `langextract` package. If you are running this from the
   repository root, you can install it in editable mode:
   
   pip install -e .

2. Install the optional 'education' plugin dependencies:

   pip install .[education]

Once the dependencies are installed, you can run this script to see how the
education analysis works.
"""
import asyncio
import json
from unittest.mock import patch, MagicMock

# Import the necessary components from the education plugin
from langextract.plugins.education.education import analyze_student_learning
from langextract import data

# Sample student learning material
STUDENT_TEXT = [
    """
    I'm finding it hard to understand photosynthesis. The textbook explanation
    is a bit dry. I watched a video with animations of the process, and it
    started to make more sense. I think I get the light-dependent reactions,
    but the Calvin cycle is still confusing. Maybe if I could draw it out?
    """,
    """
    We did a group experiment to see how light intensity affects the rate of
    photosynthesis. It was great! I was responsible for measuring the oxygen
    bubbles. Seeing the direct result of changing the light was really helpful.
    I feel much more confident about this topic now.
    """
]

# --- Mocking the Language Model ---
# In a real scenario, the system would call a Language Model API.
# For this tutorial, we will mock the response to avoid needing an API key.

# This is a sample response that the LLM might return.
MOCK_EXTRACTIONS = [
    data.Extraction(
        extraction_class="concept_understanding",
        extraction_text="photosynthesis",
        attributes={
            "understanding_level": "0.6",
            "cognitive_level": "understand",
            "confidence": "0.8"
        }
    ),
    data.Extraction(
        extraction_class="learning_style",
        extraction_text="watched a video with animations",
        attributes={"style": "visual", "effectiveness": "high"}
    ),
    data.Extraction(
        extraction_class="learning_style",
        extraction_text="group experiment... Seeing the direct result",
        attributes={"style": "kinesthetic", "effectiveness": "high"}
    ),
    data.Extraction(
        extraction_class="difficulty_area",
        extraction_text="the Calvin cycle is still confusing",
        attributes={"difficulty_type": "specific_concept"}
    ),
]

async def main():
    """
    Main function to run the education analysis tutorial.
    """
    print("--- Running LangExtract Education Plugin Tutorial ---")
    print("\nAnalyzing student learning materials...")

    # We use a patch to replace the actual `extract` function with a mock
    # that returns our predefined data.
    with patch('langextract.plugins.education.education.extract') as mock_extract:
        # Configure the mock to return a predefined AnnotatedDocument
        mock_annotated_document = data.AnnotatedDocument(
            document_id="mock_doc",
            text="\n".join(STUDENT_TEXT),
            extractions=MOCK_EXTRACTIONS
        )
        # The function is async, so we use an AsyncMock if needed,
        # but here we can just return the value directly from the mock.
        mock_extract.return_value = mock_annotated_document

        # Run the analysis function
        analysis_result = await analyze_student_learning(
            student_materials=STUDENT_TEXT,
            student_id="student_123",
            api_key="DUMMY_API_KEY",  # A dummy key is fine due to mocking
            generate_recommendations=True
        )

    print("\n--- Analysis Complete ---")
    print("\nHere are the results:\n")

    # Pretty-print the JSON result
    # We use default=str to handle datetime objects that are not JSON serializable by default.
    print(json.dumps(analysis_result, indent=2, default=str))

    print("\n--- Tutorial Finished ---")
    print("\nTo run this yourself, execute `python education_tutorial.py` in your terminal.")


if __name__ == "__main__":
    asyncio.run(main())
