import re
import json


# ============================================================
# LOAD KEYWORDS
# ============================================================

def load_keywords():

    with open("keywords.json", "r", encoding="utf-8") as file:
        return json.load(file)


# ============================================================
# NORMALIZE TEXT
# ============================================================

def normalize_text(text):

    # Convert everything to lowercase
    text = text.lower()

    # Treat hyphens as spaces
    # Example:
    # machine-learning -> machine learning
    text = text.replace("-", " ")

    # Treat multiple spaces as one space
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ============================================================
# CHECK WHETHER KEYWORD EXISTS
# ============================================================

def keyword_exists(text, keyword):

    keyword = keyword.lower()

    # Normalize hyphens
    keyword = keyword.replace("-", " ")

    # Special handling for short/symbol-based languages
    special_keywords = {
        "c++": r"(?<!\w)c\+\+(?!\w)",
        "c#": r"(?<!\w)c#(?!\w)",
        "c": r"(?<![a-z+#])c(?![a-z+#])",
        "r": r"(?<![a-z])r(?![a-z])"
    }

    if keyword in special_keywords:

        return re.search(
            special_keywords[keyword],
            text,
            re.IGNORECASE
        ) is not None

    # Normal matching
    pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

    return re.search(
        pattern,
        text,
        re.IGNORECASE
    ) is not None


# ============================================================
# FIND MATCHES
# ============================================================

def find_matches(text, aliases):

    matches = []

    for category, keywords in aliases.items():

        for keyword in keywords:

            if keyword_exists(text, keyword):

                # Prevent duplicate results
                if category not in matches:
                    matches.append(category)

                break

    return matches


# ============================================================
# EXTRACT INFORMATION
# ============================================================

def extract_information(text, keywords):

    # Normalize input
    text = normalize_text(text)

    result = {

        "skills": find_matches(
            text,
            keywords["skills"]
        ),

        "technologies": find_matches(
            text,
            keywords["technologies"]
        ),

        "languages": find_matches(
            text,
            keywords["languages"]
        )
    }

    return result


# ============================================================
# CHECK WHETHER INFORMATION WAS FOUND
# ============================================================

def has_information(result):

    return (
        len(result["skills"]) > 0
        or len(result["technologies"]) > 0
        or len(result["languages"]) > 0
    )


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    print("========================================")
    print("          AI RECRUITER")
    print("          PART 1 - EXTRACTION")
    print("========================================")

    # Load keyword database
    keywords = load_keywords()

    # Get candidate input
    text = input("\nDescribe your experience: ")

    # Validate empty input
    if not text.strip():

        print(
            "\nPlease enter information "
            "about your experience."
        )

    else:

        # Extract information
        result = extract_information(
            text,
            keywords
        )

        # Display result
        print("\nExtracted Information:")

        print(
            json.dumps(
                result,
                indent=4
            )
        )

        # Display status
        if has_information(result):

            print(
                "\n✓ Relevant information detected."
            )

        else:

            print(
                "\nNo known skills, technologies, "
                "or programming languages were detected."
            )