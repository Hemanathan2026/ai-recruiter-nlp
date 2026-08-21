import streamlit as st

from nlp_extractor import (
    load_keywords,
    extract_information,
    has_information
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Recruiter",
    page_icon="🤖",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 24px;
        font-weight: 600;
        margin-top: 20px;
    }

    .info-box {
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #dddddd;
        margin-bottom: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🤖 AI Recruiter</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Candidate Information Extraction System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# LOAD KEYWORDS
# ============================================================

keywords = load_keywords()


# ============================================================
# INPUT SECTION
# ============================================================

st.markdown(
    '<div class="section-title">📝 Candidate Experience</div>',
    unsafe_allow_html=True
)

st.write(
    "Describe the candidate's experience in natural language."
)

text = st.text_area(
    "Experience",
    placeholder=(
        "Example:\n"
        "I have worked on machine learning and computer "
        "vision projects using Python, TensorFlow and OpenCV."
    ),
    height=180,
    label_visibility="collapsed"
)


# ============================================================
# EXTRACT BUTTON
# ============================================================

if st.button(
    "🔍 Extract Candidate Information",
    use_container_width=True
):

    if not text.strip():

        st.warning(
            "⚠️ Please enter some candidate experience first."
        )

    else:

        # Extract information
        result = extract_information(
            text,
            keywords
        )

        st.divider()

        # ====================================================
        # RESULT STATUS
        # ====================================================

        if has_information(result):

            st.success(
                "✅ Candidate information successfully extracted."
            )

        else:

            st.info(
                "ℹ️ No known skills, technologies, "
                "or programming languages were detected."
            )


        # ====================================================
        # RESULTS
        # ====================================================

        st.markdown(
            '<div class="section-title">📊 Extracted Information</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)


        # ====================================================
        # SKILLS
        # ====================================================

        with col1:

            st.subheader("🧠 Skills")

            if result["skills"]:

                for skill in result["skills"]:
                    st.write(f"• {skill.title()}")

            else:

                st.write("No skills detected.")


        # ====================================================
        # TECHNOLOGIES
        # ====================================================

        with col2:

            st.subheader("🛠️ Technologies")

            if result["technologies"]:

                for technology in result["technologies"]:
                    st.write(f"• {technology}")

            else:

                st.write("No technologies detected.")


        # ====================================================
        # LANGUAGES
        # ====================================================

        with col3:

            st.subheader("💻 Languages")

            if result["languages"]:

                for language in result["languages"]:
                    st.write(f"• {language}")

            else:

                st.write("No programming languages detected.")


        # ====================================================
        # JSON OUTPUT
        # ====================================================

        st.divider()

        st.markdown(
            '<div class="section-title">📄 JSON Output</div>',
            unsafe_allow_html=True
        )

        st.json(result)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "AI Recruiter • Part 1 • Candidate Information Extraction"
)