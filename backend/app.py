from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)

# Home route (for testing)
@app.route("/")
def home():
    return "Movie Recommendation Backend is running"

# Load dataset
df = pd.read_csv("movies.csv")
df["combined"] = df["genre"].fillna("") + " " + df["overview"].fillna("")

# ML model
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["combined"])
similarity = cosine_similarity(tfidf_matrix)

def recommend_movies(movie):
    index = df[df["title"].str.lower() == movie.lower()].index
    if len(index) == 0:
        return None

    idx = index[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    results = []
    for i in scores:
        results.append({
            "title": df.iloc[i[0]]["title"],
            "poster": df.iloc[i[0]]["poster"]
        })
    return results

@app.route("/recommend", methods=["GET"])
def recommend():
    movie = request.args.get("movie")
    if not movie:
        return jsonify({"error": "Movie name is required"}), 400

    recommendations = recommend_movies(movie)
    if recommendations is None:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify(recommendations)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
