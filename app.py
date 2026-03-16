import streamlit as st
import openai
import os
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Movie Concept Generator")

st.title("Movie Concept Generator")
st.write("Enter your genre/theme and get a movie concept")

idea = st.text_input("Describe your movie idea",
                     placeholder="e.g. A psychological thriller set in a futuristic underwater city")

if st.button("Generate Movie Titles") and idea:
    with st.spinner("Generating movie titles..."):
        prompt = f"Suggest 5 creative, compelling, and cinematic movie titles for the following concept:\n\n{idea}"
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a Hollywood screenwriter and creative director."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=100
            )
            st.session_state.movie_titles = response.choices[0].message.content.strip()
            st.success("Here are some movie title ideas:")
            st.write(st.session_state.movie_titles)
        except Exception as e:
            st.error(f"An error occurred: {e}")

if idea and 'movie_titles' in st.session_state:
    st.markdown("---")
    st.subheader("📝 Generate Taglines")

    movie_titles_list = [
        title.strip() for title in st.session_state.movie_titles.split("\n") if title.strip()]
    selected_title = st.selectbox(
        "Pick a movie title to generate taglines for:", movie_titles_list, key="tagline_select")
    st.session_state.selected_title = selected_title

    if st.button("Generate Taglines") and selected_title:
        with st.spinner("Writing cinematic taglines..."):
            tagline_prompt = f"Write 3 short, gripping movie taglines for a film titled '{selected_title}'. Make sure they align with this concept: {idea}"
            try:
                tagline_response = openai.chat.completions.create(
                    model="gemini-3.1-pro-preview",
                    messages=[
                        {"role": "system",
                            "content": "You are a Hollywood screenwriter and creative director."},
                        {"role": "user", "content": tagline_prompt}
                    ],
                    temperature=0.8,
                    max_tokens=100
                )
                taglines = tagline_response.choices[0].message.content
                st.success("Here are your taglines:")
                st.write(taglines)
            except Exception as e:
                st.error(f"Error: {e}")

if idea and 'selected_title' in st.session_state and st.session_state.selected_title:
    st.markdown("---")
    st.subheader("🎨 Generate a Movie Poster with AI")
    poster_style = st.text_input(
        "Describe your poster style (e.g., dark and moody, vibrant, retro)", "cinematic, dramatic")
    if st.button("Generate Movie Poster"):
        with st.spinner("Designing your movie poster..."):
            image_prompt = f"Movie poster for a film called '{st.session_state.selected_title}'. Style: {poster_style}. Concept: {idea}"
            try:
                dalle_response = openai.images.generate(
                    prompt=image_prompt,
                    n=1,
                    size="512x512"
                )
                image_url = dalle_response.data[0].url
                st.image(image_url, caption="AI-Generated Movie Poster")
            except Exception as e:
                st.error(f"Poster generation failed: {e}")