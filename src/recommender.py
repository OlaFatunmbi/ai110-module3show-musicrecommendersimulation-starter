import csv
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple

# ---------------------------------------------------------------------------
# Algorithm Recipe
#
# Each song gets a score = sum of (feature_score * weight).
#   - Categorical features (genre, mood): 1.0 for an exact match, else 0.0
#   - Numeric features (energy, valence): 1 - |song_value - target|, so a
#     perfect match scores 1.0 and the score falls as the gap grows. This
#     rewards CLOSENESS, not just higher or lower values.
#   - Acousticness: reward acoustic songs if the user likes acoustic,
#     otherwise reward non-acoustic songs.
# Features the user did not specify are skipped.
# ---------------------------------------------------------------------------
WEIGHTS = {
    "genre": 2.0,
    "mood": 1.0,
    "energy": 2.0,
    "valence": 1.0,
    "acoustic": 0.5,
}


@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


def _profile_to_prefs(user: UserProfile) -> Dict:
    """Convert a UserProfile into the dict format score_song expects."""
    return {
        "genre": user.favorite_genre,
        "mood": user.favorite_mood,
        "energy": user.target_energy,
        "likes_acoustic": user.likes_acoustic,
    }


class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return the top k songs for a UserProfile, ranked by score."""
        prefs = _profile_to_prefs(user)
        scored = [(score_song(prefs, asdict(s))[0], s) for s in self.songs]
        # Sort by score (high to low); title breaks ties so output is stable.
        scored.sort(key=lambda pair: (-pair[0], pair[1].title))
        return [song for _, song in scored[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Return a one-line text explanation of why a song got its score."""
        score, reasons = score_song(_profile_to_prefs(user), asdict(song))
        if not reasons:
            return f"Score {score:.2f}: no matching preferences"
        return f"Score {score:.2f}: " + "; ".join(reasons)


def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from a CSV file into dicts with numeric fields converted."""
    int_fields = ("id", "tempo_bpm")
    float_fields = ("energy", "valence", "danceability", "acousticness")

    songs: List[Dict] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for field in int_fields:
                row[field] = int(row[field])
            for field in float_fields:
                row[field] = float(row[field])
            songs.append(row)

    print(f"Loaded songs: {len(songs)}")
    return songs


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score one song against user preferences, returning (score, reasons)."""
    score = 0.0
    reasons: List[str] = []

    # Categorical features: all-or-nothing bonus
    if "genre" in user_prefs and song["genre"] == user_prefs["genre"]:
        points = WEIGHTS["genre"]
        score += points
        reasons.append(f"genre match (+{points:.1f})")

    if "mood" in user_prefs and song["mood"] == user_prefs["mood"]:
        points = WEIGHTS["mood"]
        score += points
        reasons.append(f"mood match (+{points:.1f})")

    # Numeric features: reward closeness to the target
    for feature in ("energy", "valence"):
        if feature in user_prefs:
            closeness = 1.0 - abs(song[feature] - user_prefs[feature])
            closeness = max(0.0, closeness)
            points = closeness * WEIGHTS[feature]
            score += points
            reasons.append(
                f"{feature} closeness: song {song[feature]:.2f} vs "
                f"target {user_prefs[feature]:.2f} (+{points:.2f})"
            )

    # Acousticness: direction depends on the user's preference
    if "likes_acoustic" in user_prefs:
        if user_prefs["likes_acoustic"]:
            closeness = song["acousticness"]
            label = "acoustic sound"
        else:
            closeness = 1.0 - song["acousticness"]
            label = "non-acoustic sound"
        points = closeness * WEIGHTS["acoustic"]
        score += points
        reasons.append(f"{label} (+{points:.2f})")

    return score, reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Score every song and return the top k as (song, score, explanation)."""
    # Judge every song with score_song, keeping (song, score, explanation)
    scored = [
        (song, score, "; ".join(reasons))
        for song in songs
        for score, reasons in [score_song(user_prefs, song)]
    ]

    # sorted() returns a NEW list and leaves `scored` (and `songs`) untouched.
    # Negative score = highest first; title breaks ties so results are stable.
    ranked = sorted(scored, key=lambda item: (-item[1], item[0]["title"]))
    return ranked[:k]