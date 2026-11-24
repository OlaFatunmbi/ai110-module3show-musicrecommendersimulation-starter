# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Explain your design in plain language.
Real-world platforms like Spotify combine collaborative filtering (learning from
many users' likes, skips and playlists) with content-based filtering (comparing
song attributes). My version is content-based only: with one user and a small
catalog, it scores each song by how closely it matches a single taste profile.

-What features does each `Song` use?
- `genre` and `mood` (categorical): checked for an exact match with the user's favorites
- `energy` and `valence` (numeric, 0 to 1): scored by closeness to the user's targets
- `acousticness` (numeric, 0 to 1): rewarded or penalized depending on whether the user likes acoustic music
- Also stored but not scored: `id`, `title`, `artist`, `tempo_bpm`, `danceability`
  (tempo and danceability mostly repeat what energy already captures)

- What information does `UserProfile` store?
- `favorite_genre`: the genre they want (for example, "lofi")
- `favorite_mood`: the mood they want (for example, "chill")
- `target_energy`: a number from 0 to 1 for how energetic they want songs to be
- `likes_acoustic`: True or False for whether they prefer acoustic sounds

How does the `Recommender` compute a score for each song?

-Algorithm Recipe: each song's score is the sum of
- +2.0 for a genre match
- +1.0 for a mood match
- up to +2.0 for energy closeness: (1 - |song energy - target|) x 2.0
- up to +1.0 for valence closeness, calculated the same way
- up to +0.5 for acousticness (high if the user likes acoustic, low if not)

Features the user did not specify are skipped. Each point awarded is recorded
as a reason, so every recommendation can be explained.

-How do you choose which songs to recommend?
- Score every song in the catalog
- Sort from highest to lowest (title breaks ties so results are repeatable)
- Return the top k songs (default 5) with their scores and explanations

Data flow: `User prefs + songs.csv -> score every song -> sort high to low -> top k with reasons`

Expected biases
- Exact-match genre and mood are all-or-nothing: "indie pop" gets no credit for a
  "pop" fan, and "focused" gets no credit for a "chill" fan, even when the sound
  is nearly identical.
- A genre match (+2.0) can lift a poor sound match above a better one in a
  different genre, so the system may over-prioritize genre.
- The catalog is tiny (16 songs) and most genres have only one song, so genre
  matching rarely helps beyond lofi and pop.
- One profile can't represent someone who likes both intense and chill music.
- Ties are broken alphabetically by title, which slightly favors songs early in
  the alphabet.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Starter profile: `{"genre": "pop", "mood": "happy", "energy": 0.8}`

```
Loaded songs: 16
================================================================
MUSIC RECOMMENDER - TOP PICKS
================================================================
Profile: genre=pop, mood=happy, energy=0.8
----------------------------------------------------------------
1. Sunrise City by Neon Echo
   Genre: pop | Mood: happy
   Score: 4.96
   Reasons:
     - genre match (+2.0)
     - mood match (+1.0)
     - energy closeness: song 0.82 vs target 0.80 (+1.96)
----------------------------------------------------------------
2. Gym Hero by Max Pulse
   Genre: pop | Mood: intense
   Score: 3.74
   Reasons:
     - genre match (+2.0)
     - energy closeness: song 0.93 vs target 0.80 (+1.74)
----------------------------------------------------------------
3. Rooftop Lights by Indigo Parade
   Genre: indie pop | Mood: happy
   Score: 2.92
   Reasons:
     - mood match (+1.0)
     - energy closeness: song 0.76 vs target 0.80 (+1.92)
----------------------------------------------------------------
4. Concrete Crown by Kid Verse
   Genre: hip hop | Mood: confident
   Score: 1.96
   Reasons:
     - energy closeness: song 0.78 vs target 0.80 (+1.96)
----------------------------------------------------------------
5. Night Drive Loop by Neon Echo
   Genre: synthwave | Mood: moody
   Score: 1.90
   Reasons:
     - energy closeness: song 0.75 vs target 0.80 (+1.90)
----------------------------------------------------------------
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



