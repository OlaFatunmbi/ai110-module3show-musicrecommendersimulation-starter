"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from src.recommender import load_songs, recommend_songs


def print_recommendations(user_prefs: dict, recommendations: list) -> None:
    """Print the profile and each recommendation in a readable layout."""
    width = 64
    print("=" * width)
    print("MUSIC RECOMMENDER - TOP PICKS")
    print("=" * width)
    print("Profile: " + ", ".join(f"{key}={value}" for key, value in user_prefs.items()))
    print("-" * width)

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(f"{rank}. {song['title']} by {song['artist']}")
        print(f"   Genre: {song['genre']} | Mood: {song['mood']}")
        print(f"   Score: {score:.2f}")
        print("   Reasons:")
        for reason in explanation.split("; "):
            print(f"     - {reason}")
        print("-" * width)


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Starter example profile
    user_prefs = {"genre": "pop", "mood": "happy", "energy": 0.8}

    # My taste profile (swap in to try it)
    # user_prefs = {
    #     "genre": "lofi",
    #     "mood": "chill",
    #     "energy": 0.40,
    #     "valence": 0.60,
    #     "likes_acoustic": True,
    # }

    recommendations = recommend_songs(user_prefs, songs, k=5)
    print_recommendations(user_prefs, recommendations)


if __name__ == "__main__":
    main()