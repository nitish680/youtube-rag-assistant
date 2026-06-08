import streamlit as st

from transcript import get_transcript
from RAG_NEW import (
    create_chunks,
    create_vector_db,
    ask_question
)

st.set_page_config(
    page_title="YouTube RAG Assistant",
    page_icon="🎥"
)

st.title("🎥 YouTube RAG Assistant")

youtube_url = st.text_input(
    "Enter YouTube URL"
)

if st.button("Process Video"):

    if not youtube_url:
        st.warning("Please enter a YouTube URL")

    else:
        try:

            with st.spinner("Fetching transcript..."):
                transcript = get_transcript(
                    youtube_url
                )

            with st.spinner("Creating chunks..."):
                chunks = create_chunks(
                    transcript
                )

            with st.spinner("Building vector database..."):
                db = create_vector_db(
                    chunks
                )

            st.session_state.db = db

            st.success(
                "Video processed successfully!"
            )

        except Exception as e:
            st.error(
                f"Error: {str(e)}"
            )

question = st.text_input(
    "Ask a question about the video"
)

if st.button("Ask"):

    if "db" not in st.session_state:
        st.warning(
            "Please process a video first."
        )

    elif not question:
        st.warning(
            "Please enter a question."
        )

    else:
        try:

            answer = ask_question(
                st.session_state.db,
                question
            )

            st.subheader("Answer")
            st.write(answer)

        except Exception as e:
            st.error(
                f"Error: {str(e)}"
            )