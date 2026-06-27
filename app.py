import os
import pickle
import pandas as pd
import requests
import streamlit as st
import gdown

# ==========================================
# 1. PAGE SETUP & DESIGN
# ==========================================
st.set_page_config(
    page_title="🎬 AI Movie Recommender",
    page_icon="🍿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# This CSS block creates the beautiful Netflix-like dark theme
st.markdown("""
<style>
    /* Hide the default Streamlit top menu and footer for a cleaner look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Deep, cinematic background gradient */
    .stApp {
        background-color: #0b0f19;
        background-image: radial-gradient(circle at 50% 0%, #1f2937 0%, #0b0f19 70%);
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }

    /* The big title at the top */
    .hero-container {
        text-align: center;
        padding: 4rem 0 2rem 0;
    }
    .hero-title {
        font-size: 3.5rem;
        font-weight: 900;
        letter-spacing: -1px;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .hero-subtitle {
        font-size: 1.2rem;
        color: #94a3b8;
        font-weight: 400;
    }

    /* Styling the search dropdown */
    .stSelectbox > div > div {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 8px;
        color: white;
    }

    /* The 'Generate Recommendations' button */
    .stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 700;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.4);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(37, 99, 235, 0.6);
        background: linear-gradient(135deg, #60a5fa 0%, #3b82f6 100%);
    }

    /* The individual movie card row */
    .movie-row {
        display: flex;
        flex-direction: row;
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 20px;
        margin-bottom: 24px;
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
        gap: 24px;
    }
    .movie-row:hover {
        transform: translateY(-5px) scale(1.01);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
        border-color: rgba(59, 130, 246, 0.5);
    }
    
    /* Movie Poster Image */
    .movie-poster {
        flex-shrink: 0;
        width: 200px;
        border-radius: 12px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.5);
        object-fit: cover;
    }

    /* Right side containing all the text details */
    .movie-content {
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        flex-grow: 1;
    }
    
    .movie-title {
        font-size: 1.8rem;
        font-weight: 800;
        color: #f8fafc;
        margin: 0 0 8px 0;
        line-height: 1.2;
    }
    
    /* Small badges (Rating, Year, Genre) */
    .movie-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 12px;
        align-items: center;
        margin-bottom: 12px;
        font-size: 0.95rem;
        color: #cbd5e1;
    }
    .meta-badge {
        background: rgba(255, 255, 255, 0.1);
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
    }
    .rating-badge {
        background: rgba(245, 158, 11, 0.2);
        color: #fbbf24;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 700;
    }
    .watch-badge {
        background: rgba(16, 185, 129, 0.2);
        color: #10b981;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 700;
    }
    .keywords-badge {
        background: rgba(168, 85, 247, 0.2);
        color: #c084fc;
        padding: 4px 10px;
        border-radius: 6px;
        font-weight: 600;
    }
    
    /* Starring cast section */
    .movie-cast {
        font-size: 0.95rem;
        color: #94a3b8;
        margin-bottom: 12px;
    }
    .cast-highlight {
        color: #e2e8f0;
        font-weight: 600;
    }

    /* The plot summary text */
    .movie-overview {
        font-size: 1.05rem;
        line-height: 1.6;
        color: #cbd5e1;
        margin: 0 0 16px 0;
    }
    
    /* Red 'Watch Trailer' button */
    .trailer-btn {
        display: inline-block;
        background: #ef4444;
        color: white !important;
        text-decoration: none;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: 700;
        font-size: 0.95rem;
        transition: all 0.3s ease;
        margin-top: auto;
        align-self: flex-start;
    }
    .trailer-btn:hover {
        background: #dc2626;
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.4);
    }

    /* Make it look good on mobile phones too */
    @media (max-width: 768px) {
        .movie-row {
            flex-direction: column;
            align-items: center;
            text-align: center;
        }
        .movie-meta {
            justify-content: center;
        }
        .trailer-btn {
            align-self: center;
        }
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. DATA LOADING & PREPARATION
# ==========================================
TMDB_API_KEY = "937da19a50e909fe0f0b7f75ccf6f502"

@st.cache_resource
def load_movie_data():
    """
    Loads our machine learning models and movie database.
    If the huge similarity file is missing, it grabs it from Google Drive automatically!
    """
    if not os.path.exists("similarity.pkl"):
        google_drive_file_id = "1DLpfhkFYrUUKEI-_X2yoijR4bof6TfqH"
        download_url = f"https://drive.google.com/uc?id={google_drive_file_id}"
        gdown.download(download_url, "similarity.pkl", quiet=False)

    # Load the pandas dataframe containing movie names
    movies_df = pickle.load(open('movies.pkl', 'rb'))
    
    # Load the machine learning similarity matrix
    with open("similarity.pkl", "rb") as file:
        similarity_matrix = pickle.load(file)
        
    return movies_df, similarity_matrix

# Load the data once when the app starts
movie_database, ai_similarity_scores = load_movie_data()
all_movie_titles = movie_database['title'].values


# ==========================================
# 3. CORE LOGIC (API & RECOMMENDATIONS)
# ==========================================
@st.cache_data(ttl=86400, show_spinner=False)
def fetch_movie_info_from_tmdb(movie_id):
    """
    Given a Movie ID, this function talks to the TMDb website to fetch 
    all the cool details like posters, trailers, and cast.
    It remembers (caches) the answer for 24 hours so it's super fast!
    """
    # We ask TMDb for the main info, plus credits (cast), videos (trailers), providers (streaming), and keywords
    api_url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&append_to_response=credits,videos,watch/providers,keywords"
    
    try:
        response = requests.get(api_url, timeout=5)
        
        # If the API didn't like our request, raise an error to trigger the fallback
        if response.status_code != 200:
            raise Exception("TMDb API Error")
            
        movie_data = response.json()
        
        # Grab the poster image (we use w500 for high quality)
        poster_path = movie_data.get('poster_path')
        poster = f"https://image.tmdb.org/t/p/w500/{poster_path}" if poster_path else None
        
        # Grab the rating out of 10 and the release year
        rating = round(movie_data.get('vote_average', 0), 1)
        year = movie_data.get('release_date', '')[:4]
        
        # Grab the plot summary and top 3 genres
        overview = movie_data.get('overview', 'No summary available.')
        genres = ", ".join([genre['name'] for genre in movie_data.get('genres', [])[:3]])
        
        # Get the top 5 actors starring in the movie
        cast_list = movie_data.get('credits', {}).get('cast', [])
        cast = ", ".join([actor['name'] for actor in cast_list[:5]])
        
        # Search the videos list to find the official YouTube Trailer
        trailer_url = None
        for video in movie_data.get('videos', {}).get('results', []):
            if video.get('site') == 'YouTube' and video.get('type') == 'Trailer':
                trailer_url = f"https://www.youtube.com/watch?v={video.get('key')}"
                break
                
        # Find where we can stream it (Checking India first, then US as fallback)
        providers = movie_data.get('watch/providers', {}).get('results', {})
        local_providers = providers.get('IN') or providers.get('US') or {}
        streaming_platforms = local_providers.get('flatrate', [])
        streaming_on = ", ".join([platform['provider_name'] for platform in streaming_platforms[:2]]) if streaming_platforms else None
        
        # Find exactly why this movie matches (Keywords like "Space", "Aliens")
        keywords_list = movie_data.get('keywords', {}).get('keywords', [])
        keywords = ", ".join([keyword['name'].title() for keyword in keywords_list[:3]])

        # Package everything up and send it back
        return {
            'poster': poster,
            'rating': rating,
            'year': year,
            'overview': overview,
            'genres': genres,
            'cast': cast if cast else "Unknown",
            'trailer_url': trailer_url,
            'streaming_on': streaming_on,
            'keywords': keywords if keywords else "Similar Vibe"
        }
        
    except Exception:
        # If anything goes wrong (no internet, bad ID), we fail gracefully like a human!
        return {
            'poster': None,
            'rating': 0,
            'year': '—',
            'overview': "Oops! We couldn't grab the full details for this one right now, but our AI still thinks it's a fantastic match for you!",
            'genres': 'Unknown',
            'cast': 'Unknown',
            'trailer_url': None,
            'streaming_on': None,
            'keywords': "Similar Vibe"
        }

def get_recommendations(selected_movie_title):
    """
    Finds the 5 movies that are mathematically most similar 
    to the user's choice using our AI similarity matrix.
    """
    # Find which row number our selected movie is in
    movie_index = movie_database[movie_database['title'] == selected_movie_title].index[0]
    
    # Grab the similarity scores for this movie compared to ALL other movies
    similarity_scores = ai_similarity_scores[movie_index]
    
    # Sort the scores from highest to lowest and pick the top 5 (skipping the 1st one since it's the movie itself)
    top_5_matches = sorted(list(enumerate(similarity_scores)), reverse=True, key=lambda x: x[1])[1:6]

    # For each match, fetch its details and add it to our results list
    recommended_movies = []
    for match in top_5_matches:
        movie_id = movie_database.iloc[match[0]].movie_id
        movie_title = movie_database.iloc[match[0]].title
        
        details = fetch_movie_info_from_tmdb(movie_id)
        details['title'] = movie_title
        
        recommended_movies.append(details)
        
    return recommended_movies


# ==========================================
# 4. THE USER INTERFACE
# ==========================================

# Display the main header
st.markdown("""
<div class="hero-container">
    <div class="hero-title">AI Movie Matchmaker</div>
    <div class="hero-subtitle">Discover your next favorite film powered by machine learning</div>
</div>
""", unsafe_allow_html=True)

# Create a centered search bar using Streamlit columns
left_spacer, center_column, right_spacer = st.columns([1, 2, 1])

with center_column:
    user_choice = st.selectbox(
        'Select a movie you love', 
        all_movie_titles, 
        label_visibility="collapsed",
        index=0
    )
    # Add a little space before the button
    st.markdown("<br>", unsafe_allow_html=True)
    generate_btn = st.button('✨ Generate Recommendations ✨')

# If the user clicked the button, let's show them the magic!
if generate_btn:
    # A stylish divider line
    st.markdown("<hr style='border-color: #334155; margin: 3rem 0;'>", unsafe_allow_html=True)
    
    # Show a loading spinner while the AI thinks
    with st.spinner('Analyzing patterns and fetching details...'):
        top_matches = get_recommendations(user_choice)

    st.markdown("<h3 style='color: white; margin-bottom: 1.5rem; font-weight: 800;'>Top 5 Matches For You:</h3>", unsafe_allow_html=True)

    # Loop through each recommended movie and draw a beautiful card for it
    for movie in top_matches:
        # If there's no poster, use a neat placeholder image
        poster_url = movie['poster'] if movie['poster'] else "https://via.placeholder.com/500x750/1e293b/ffffff?text=No+Poster"
        
        # Only show these badges if the data actually exists!
        streaming_badge = f'<span class="watch-badge">📺 Streaming on: {movie["streaming_on"]}</span>' if movie['streaming_on'] else ""
        keywords_badge = f'<span class="keywords-badge">💡 Vibe: {movie["keywords"]}</span>' if movie['keywords'] else ""
        trailer_btn = f'<a href="{movie["trailer_url"]}" target="_blank" class="trailer-btn">▶ Watch Trailer</a>' if movie['trailer_url'] else ""
        
        # We put everything in one solid block so Streamlit renders it perfectly without glitching
        html_card = (
            f'<div class="movie-row">'
            f'<img src="{poster_url}" class="movie-poster" alt="{movie["title"]}">'
            f'<div class="movie-content">'
            f'<h2 class="movie-title">{movie["title"]}</h2>'
            f'<div class="movie-meta">'
            f'<span class="rating-badge">⭐ {movie["rating"]}/10</span> '
            f'<span class="meta-badge">📅 {movie["year"]}</span> '
            f'<span class="meta-badge">🎭 {movie["genres"]}</span> '
            f'{streaming_badge} {keywords_badge}'
            f'</div>'
            f'<div class="movie-cast"><span class="cast-highlight">Starring:</span> {movie["cast"]}</div>'
            f'<p class="movie-overview">{movie["overview"]}</p>'
            f'{trailer_btn}</div>'
            f'</div>'
        )
        
        # Finally, draw it on the screen!
        st.markdown(html_card, unsafe_allow_html=True)
