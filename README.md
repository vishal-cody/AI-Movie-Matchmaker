<div align="center">
  <h1>🍿 AI Movie Matchmaker</h1>
  <p><i>Your personal, AI-powered movie guru. Built with Machine Learning and a whole lot of love for cinema.</i></p>
  
  [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-1.20+-FF4B4B.svg)](https://streamlit.io/)
  [![TMDb API](https://img.shields.io/badge/API-TMDb-01b4e4.svg)](https://www.themoviedb.org/)
  [![Machine Learning](https://img.shields.io/badge/ML-Content--Based--Filtering-brightgreen.svg)]()
</div>

<br>

## 👋 Hey there! Welcome to the AI Movie Matchmaker

Ever spent 45 minutes scrolling through Netflix just trying to find something to watch? Same here. That's exactly why I built this project! 

The **AI Movie Matchmaker** isn't just a basic search tool. It actually *understands* movies. By using Machine Learning (specifically Cosine Similarity), it analyzes the plot, genres, cast, and keywords of thousands of films to find the perfect mathematical match for your tastes. It wraps all of this complex math into a beautiful, buttery-smooth cinematic UI that feels like a premium streaming app.

*(Pro tip: Drop a screenshot of the app running right here!)*
> `![App Screenshot](screenshot.png)`

---

## ✨ Why this app is awesome (Features)

* **🧠 It actually understands vibes:** It doesn't just match genres. Our ML model finds movies with similar themes, keywords, and plot structures.
* **🎥 Rich, Real-time Data:** By hooking into the **TMDb API**, it instantly fetches gorgeous high-res posters, official release years, and up-to-date user ratings.
* **📺 "Where do I watch it?"** Found a movie you like? The app automatically checks if it's currently streaming on Netflix, Hulu, Prime Video, etc., in your region.
* **🍿 Instant Trailers:** A dedicated YouTube button lets you watch the official trailer without ever leaving the app or opening a new tab.
* **⚡ Lightning Fast:** Nobody likes waiting. By leveraging Streamlit's advanced caching (`@st.cache_data`), API responses load in literal milliseconds after the first search.
* **💅 Netflix-Style UI:** Built with custom CSS to give it a sleek, dark-mode, glass-morphic design. 

---

## 🛠️ What's under the hood?

I wanted to build something that bridges the gap between raw Data Science and clean Web Development.

* **Frontend:** [Streamlit](https://streamlit.io/) (heavily customized with raw HTML/CSS)
* **Backend Data:** Python, Pandas
* **Machine Learning:** Scikit-Learn (CountVectorizer & Cosine Similarity)
* **APIs:** TMDb (The Movie Database) API
* **Cloud Storage Tricks:** Used `gdown` to dynamically pull a massive 185MB similarity matrix directly from Google Drive so it doesn't bloat the GitHub repo!

---

## ⚙️ The Math (How it actually works)

The engine runs on a concept called **Content-Based Filtering**. Here is the TL;DR:
1. **Smashing it together:** I took metadata like genres, the plot overview, cast members, and keywords, and combined them into one massive string of text (a "tag") for every movie.
2. **Turning words into numbers:** Using vectorization, the text is converted into coordinates in a high-dimensional space.
3. **Calculating the angle:** Using **Cosine Similarity**, the app calculates the mathematical angle between every single movie vector. 
4. **The result:** When you pick a movie, the app just grabs the 5 vectors that are pointing in the exact same direction. Simple math, incredibly accurate results!

---

## 🚀 How to run it yourself

Want to play around with the code? It's super easy to get running locally.

### 1. Clone it
```bash
git clone https://github.com/yourusername/ai-movie-matchmaker.git
cd ai-movie-matchmaker
```

### 2. Install the boring stuff (Dependencies)
```bash
pip install -r requirements.txt
```

### 3. Run the magic!
```bash
streamlit run app.py
```
*(Note: The very first time you run this, it will automatically download the 185MB similarity matrix from Google Drive. Go grab a coffee, it'll just take a minute!)*

---

## 🔮 Future Improvements

I'm always looking for ways to make this project even better. Here is what's on the roadmap:
- [ ] **Collaborative Filtering:** Combine user ratings with the content-based approach to create a true Hybrid Recommendation System.
- [ ] **Mood-Based Searching:** Add a feature where users can just type "I want a dark, gritty sci-fi movie" and let an LLM filter the database.
- [ ] **User Accounts:** Allow users to save their favorite movies to a "Watchlist".
- [ ] **Dockerization:** Containerize the app so it can be deployed anywhere with a single command.

---

## 👨‍💻 Let's Connect!
Built by **Vishal Yadav**
* [Check out my GitHub](https://github.com/yourusername)
* [Connect on LinkedIn](https://linkedin.com/in/yourprofile)

<br>

<div align="center">
  <i>If you found this project cool, I'd hugely appreciate a ⭐ on the repo!</i>
</div>
