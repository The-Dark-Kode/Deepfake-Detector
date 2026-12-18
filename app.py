
import streamlit as st


def main():
    st.set_page_config(
        page_title="Deepfake Detector",
        page_icon="🔍",
        layout="centered",
    )

    st.title("Deepfake Detector")

    st.write(
        "An AI-powered application for analysing images "
        "and short videos for potential manipulation."
    )

    st.info(
        "Project setup is complete. "
        "The detection pipeline is currently under development."
    )


if __name__ == "__main__":
    main()
