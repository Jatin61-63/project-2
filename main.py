from recommendation.recommend import load_movies, get_recommendations
import os

def main():
    print("Welcome to Mood‑Based Movie Recommender")
    # Path relative
    data_path = os.path.join("data", "movies_by_mood.json")
    movies_by_mood = load_movies(data_path)

    rating = input("Please enter a movie rating (1‑5): ")
    recs, mood = get_recommendations(rating, movies_by_mood, num=3)
    if recs is None:
        print("Invalid rating. Please enter a number between 1 and 5.")
    else:
        print(f"Detected mood: {mood.capitalize()}")
        print("Here are some movie recommendations for you:")
        for i, movie in enumerate(recs, start=1):
            print(f"{i}. {movie}")

if __name__ == "__main__":
    main()
