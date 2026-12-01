"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from src.recommender import load_songs, recommend_songs

# Standard profiles: realistic, distinct tastes
STANDARD_PROFILES = {
    "High-Energy Pop": {
        "genre": "pop", "mood": "happy", "energy": 0.90,
        "valence": 0.80, "likes_acoustic": False,
    },
    "Chill Lofi": {
        "genre": "lofi", "mood": "chill", "energy": 0.40,
        "valence": 0.60, "likes_acoustic": True,
    },
    "Deep Intense Rock": {
        "genre": "rock", "mood": "intense", "energy": 0.92,
        "valence": 0.45, "likes_acoustic": False,
    },
}

# Adversarial profiles: designed to trick the scoring logic
ADVERSARIAL_PROFILES = {
    "Conflicting (high energy but melancholic)": {
        "genre": "folk", "mood": "melancholic", "energy": 0.90,
        "valence": 0.30, "likes_acoustic": False,
    },
    "Unknown genre (not in catalog)": {
        "genre": "k-pop", "mood": "happy", "energy": 0.80,
    },
    "Acoustic metalhead": {
        "genre": "metal", "mood": "aggressive", "energy": 0.97,
        "valence": 0.30, "likes_acoustic": True,
    },
    "Out-of-range energy": {
        "genre": "pop", "mood": "happy", "energy": 2.0,
    },
    "Empty profile": {},
}

PROFILES = {**STANDARD_PROFILES, **ADVERSARIAL_PROFILES}


def print_recommendations(name: str, user_prefs: dict, recommendations: list) -> None:
    """Print one profile and its ranked recommendations in a readable layout."""
    width = 64
    print("=" * width)
    print(f"PROFILE: {name}")
    print("=" * width)
    print("Prefs: " + (", ".join(f"{k}={v}" for k, v in user_prefs.items()) or "(none)"))
    print("-" * width)

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(f"{rank}. {song['title']} by {song['artist']}")
        print(f"   Genre: {song['genre']} | Mood: {song['mood']}")
        print(f"   Score: {score:.2f}")
        print("   Reasons:")
        for reason in explanation.split("; ") if explanation else ["(no matching preferences)"]:
            print(f"     - {reason}")
        print("-" * width)


def main() -> None:
    songs = load_songs("data/songs.csv")

    for name, user_prefs in PROFILES.items():
        recommendations = recommend_songs(user_prefs, songs, k=5)
        print_recommendations(name, user_prefs, recommendations)
        print()


if __name__ == "__main__":
    main()