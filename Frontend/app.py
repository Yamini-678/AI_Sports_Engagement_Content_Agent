import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="StapuBox Sports AI",
    page_icon="🏆",
    layout="centered",
)


st.title("🏆 StapuBox Sports Engagement AI")

st.write(
    "Generate AI-powered sports engagement content "
    "using historical knowledge or recent web information."
)


# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.header("Content Settings")

sport = st.sidebar.selectbox(
    "Sport",
    [
        "Cricket",
        "Football",
        "Tennis",
        "Basketball",
    ]
)

content_type = st.sidebar.selectbox(
    "Content Type",
    [
        "mcq",
        "true_false",
        "poll",
        "fill_blank",
        "guess_number",
    ]
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    [
        "easy",
        "medium",
        "hard",
    ]
)

recent = st.sidebar.checkbox(
    "Use recent/current information",
    value=False,
)


# -----------------------------
# Topic
# -----------------------------

topic = st.text_input(
    "Topic",
    placeholder="Example: 2023 World Cup"
)


generate = st.button(
    "🚀 Generate Content",
    use_container_width=True,
)


# -----------------------------
# Generate
# -----------------------------

if generate:

    if not topic.strip():

        st.warning("Please enter a topic.")

    else:

        payload = {
            "sport": sport,
            "topic": topic,
            "content_type": content_type,
            "difficulty": difficulty,
            "recent": recent,
        }

        try:

            with st.spinner("Generating content..."):

                response = requests.post(
                    f"{API_URL}/generate",
                    json=payload,
                    timeout=60,
                )

            data = response.json()

            if data.get("status") == "success":

                item = data.get("item")

                st.success(
                    "Content generated successfully!"
                )

                if item:

                    st.subheader(
                        item.get("question", "")
                    )

                    options = item.get("options")

                    if options:

                        for index, option in enumerate(
                            options,
                            start=1
                        ):

                            st.write(
                                f"**{index}.** {option}"
                            )

                    if item.get("correct_answer"):

                        st.info(
                            f"Answer: "
                            f"{item['correct_answer']}"
                        )

                    if item.get("explanation"):

                        st.write(
                            f"**Explanation:** "
                            f"{item['explanation']}"
                        )

                # -------------------------
                # Sources
                # -------------------------

                sources = data.get(
                    "sources",
                    []
                )

                if sources:

                    st.subheader("Sources")

                    for source in sources:

                        title = source.get(
                            "title",
                            "Source"
                        )

                        url = source.get(
                            "url"
                        )

                        if url:

                            st.markdown(
                                f"- [{title}]({url})"
                            )

                        else:

                            st.write(
                                f"- {title}"
                            )

            else:

                st.error(
                    data.get(
                        "message",
                        "Generation failed."
                    )
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to the FastAPI server. "
                "Make sure Uvicorn is running."
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )