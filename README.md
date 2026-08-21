# AI Recruiter – NLP Candidate Information Extractor

## Project Overview

AI Recruiter is a simple NLP-based recruitment application that extracts relevant candidate information from conversational text.

The application identifies:

- Skills
- Technologies
- Programming Languages

The extracted information is displayed in a structured JSON format.

This project implements Part 1 of the AI/ML recruitment challenge.

## Problem Statement

Candidates may describe their experience in natural conversational language instead of using a fixed resume format.

For example:

"I have experience in Python and machine learning. I built NLP applications using TensorFlow and OpenCV."

Manually identifying relevant technical skills from such descriptions can be time-consuming.

This project uses NLP and keyword/alias matching to automatically identify relevant candidate information.

## Objective

The main objective is to build an NLP-based system that can:

1. Accept conversational candidate input.
2. Process and normalize the text.
3. Identify relevant skills.
4. Identify technologies.
5. Identify programming languages.
6. Return the extracted information as structured JSON.

## Methodology

### 1. Candidate Input

The candidate enters a natural-language description of their experience.

### 2. Text Normalization

The input text is normalized before extraction.

### 3. Keyword and Alias Matching

The system uses a JSON-based keyword database.

Aliases are supported for commonly used terms.

Examples:

- AI → Artificial Intelligence
- ML → Machine Learning
- NLP → Natural Language Processing

### 4. Special Language Handling

Special handling is included for programming languages such as:

- C
- C++
- C#
- R

This prevents incorrect matches such as detecting C inside C++.

### 5. Structured Output

The extracted information is returned in JSON format:

```json
{
    "skills": [],
    "technologies": [],
    "languages": []
}

Technologies Used
  Python
  spaCy
  Streamlit
  JSON
  Regular Expressions

Project Structure
AI Recruiter
│
├── app.py
├── nlp_extractor.py
├── keywords.json
├── test_extractor.py
├── requirements.txt
└── README.md
File Description

app.py
Provides the Streamlit web interface.

nlp_extractor.py
Contains the text normalization and information extraction logic.

keywords.json
Contains skills, technologies, languages and their aliases.

test_extractor.py
Contains automated test cases for the NLP extractor.

requirements.txt
Contains the Python dependencies required to run the project.

Testing

The project includes five automated test cases covering different candidate descriptions.

The tests verify:

Python and Machine Learning extraction
NLP and TensorFlow extraction
Computer Vision, OpenCV and C++ extraction
Java, C#, R and SQL extraction
AI, ML, PyTorch and GitHub extraction

Final test result:

Test 1: PASSED
Test 2: PASSED
Test 3: PASSED
Test 4: PASSED
Test 5: PASSED


Tests passed: 5
Tests failed: 0
Example
Input
I worked with computer vision using OpenCV and C++.
Output
{
    "skills": [
        "computer vision"
    ],
    "technologies": [
        "opencv"
    ],
    "languages": [
        "c++"
    ]
}
Challenges Faced

During development, several practical challenges were encountered:

Python package installation problems
spaCy dependency/model installation issues
Limited storage space
Virtual environment setup
PowerShell execution-policy issues
JSON formatting errors
Handling special programming language names such as C++ and C#
Preventing duplicate NLP matches
Handling different ordering of extracted results during testing

These issues were resolved through debugging and incremental testing.

Results

The final system successfully extracts candidate skills, technologies and programming languages from conversational input.

The automated test suite achieved:

5/5 tests passed.

The application also provides a Streamlit-based interface for interacting with the extractor.

Future Improvements

Possible future improvements include:

Resume/PDF upload
More advanced NLP models
Semantic skill matching
Job description matching
Candidate ranking
Experience extraction
Education extraction
Database integration
Improved multilingual support

These features are outside the current Part 1 implementation.

Conclusion

The project demonstrates how a simple NLP pipeline can be used to extract structured recruitment information from conversational candidate input.

The solution focuses on a clear and understandable implementation rather than unnecessary model complexity.
