from nlp_extractor import load_keywords, extract_information


keywords = load_keywords()


test_cases = [

    {
        "input": "I am a Python developer with experience in machine learning.",
        "expected": {
            "skills": ["machine learning"],
            "technologies": [],
            "languages": ["python"]
        }
    },

    {
        "input": "I built NLP applications using Python and TensorFlow.",
        "expected": {
            "skills": ["natural language processing"],
            "technologies": ["tensorflow"],
            "languages": ["python"]
        }
    },

    {
        "input": "I worked with computer vision using OpenCV and C++.",
        "expected": {
            "skills": ["computer vision"],
            "technologies": ["opencv"],
            "languages": ["c++"]
        }
    },

    {
        "input": "I know Java, C#, R and SQL.",
        "expected": {
            "skills": [],
            "technologies": [],
            "languages": ["java", "c#", "r", "sql"]
        }
    },

    {
        "input": "I have experience with AI, ML, PyTorch and GitHub.",
        "expected": {
            "skills": [
                "artificial intelligence",
                "machine learning"
            ],
            "technologies": [
                "pytorch",
                "github"
            ],
            "languages": []
        }
    }
]


passed = 0
failed = 0


print("========================================")
print("       AI RECRUITER - TESTING")
print("========================================")


for number, test in enumerate(test_cases, start=1):

    result = extract_information(
        test["input"],
        keywords
    )

    if (
        set(result["skills"]) == set(test["expected"]["skills"])
        and
        set(result["technologies"]) == set(test["expected"]["technologies"])
        and
        set(result["languages"]) == set(test["expected"]["languages"])
    ):

        print(f"\nTest {number}: PASSED")
        passed += 1

    else:

        print(f"\nTest {number}: FAILED")

        print("Expected:")
        print(test["expected"])

        print("Got:")
        print(result)

        failed += 1


print("\n========================================")
print(f"Tests passed: {passed}")
print(f"Tests failed: {failed}")
print("========================================")


if failed == 0:

    print("🎉 All tests passed!")

else:

    print("⚠️ Some tests need attention.")