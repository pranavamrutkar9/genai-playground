import streamlit as st
from core import extract_movie_info

SAMPLES = {
    "Inception": (
        "Inception is a 2010 science fiction action film directed by Christopher Nolan. "
        "It stars Leonardo DiCaprio as Dom Cobb, a professional thief who steals information "
        "by infiltrating the subconscious of his targets, alongside Joseph Gordon-Levitt, "
        "Elliot Page, and Tom Hardy. Offered a chance to have his criminal history erased, "
        "Cobb must plant an idea into a target's mind through dream-sharing technology. "
        "Rated 8.8 on IMDb, it is praised for its mind-bending visuals, Hans Zimmer's score, "
        "and practical effects."
    ),
    "3 Idiots": (
        "3 Idiots is a 2009 Indian comedy-drama directed by Rajkumar Hirani, starring "
        "Aamir Khan, R. Madhavan, Sharman Joshi, and Kareena Kapoor. The story follows two "
        "friends searching for their long-lost college companion while recalling their "
        "engineering college days and the pressures of the education system. Holding an "
        "8.4 IMDb rating, it blends heartfelt emotion with sharp humor and memorable music."
    ),
    "Minimal Info": (
        "A lone astronaut gets stranded on Mars after a fierce dust storm forces his crew "
        "to evacuate, thinking he died. Using his ingenuity and botany skills, he fights "
        "to survive until a rescue mission can reach him."
    ),
}

st.set_page_config(page_title="CineSageAI", page_icon="🎬")
st.title("CineSageAI")
st.caption("Extract structured movie information from a movie description.")

if "movie_info" not in st.session_state:
    st.session_state.movie_info = ""

st.write("Try a sample description:")
cols = st.columns(len(SAMPLES))
for col, (label, text) in zip(cols, SAMPLES.items()):
    if col.button(label, use_container_width=True):
        st.session_state.movie_info = text

movie_info = st.text_area(
    "Movie Description",
    key="movie_info",
    height=200,
    placeholder="Enter movie description...",
)

if st.button("Extract Movie Info", type="primary"):
    if not movie_info.strip():
        st.warning("Please enter movie info.")
    else:
        try:
            with st.spinner("Extracting movie information..."):
                response = extract_movie_info(movie_info)
            st.subheader("Response")
            st.json(response.model_dump())
        except Exception as e:
            st.error(f"Something went wrong: {e}")
