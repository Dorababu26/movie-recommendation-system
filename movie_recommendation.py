import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("movies.csv")

# Combine text features
df['combined'] = df['genre'] + " " + df['overview']

# Convert text to TF-IDF vectors
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(df['combined'])

# Compute cosine similarity
similarity = cosine_similarity(tfidf_matrix)

# Recommendation function
def recommend(movie_title):
    index = df[df['title'] == movie_title].index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = scores[1:4]  # top 3
    for i in scores:
        print(df.iloc[i[0]]['title'])

# Test recommendation
print("Recommended movies for Avatar:")
recommend("Avatar")
