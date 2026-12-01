# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

Give your model a short, descriptive name.  
Example: **VibeFinder 1.0**  
 VibeMatch
---

## 2. Intended Use  

Describe what your recommender is designed to do and who it is for. 

Prompts:  

- What kind of recommendations does it generate
  - a top 5 list of songs for one user, with a score and plain-language reasons for each pick (for example, "genre match (+2.0)").
- What assumptions does it make about the user
  - they have one fixed taste profile, they can state a favorite genre, mood and target energy, and what they want now matches what they liked before.
- Is this for real users or classroom exploration
  - Classroom exploration only. It runs on a tiny made-up catalog and is not meant for real listeners.

---

## 3. How the Model Works  

Explain your scoring approach in simple language.  

Prompts:  

- What features of each song are used (genre, energy, mood, etc.)
  - genre, mood, energy (how intense it feels), valence (how bright or dark it sounds), and acousticness (how acoustic it sounds).
- What user preferences are considered
  - a favorite genre, a favorite mood, a target energy level, an optional target for brightness, and whether the user likes acoustic sounds.
- How does the model turn those into a score
  - A song gets 2 points for matching your genre and 1 point for matching your mood.
    For energy and brightness, the closer a song is to your target the more points it earns, up to 2 for energy and 1 for brightness. A song that is slightly off still earns most of the points, and one that is far off earns few.
    Acousticness adds up to half a point, depending on whether you like acoustic music.
    Every song is scored, the scores are sorted from highest to lowest, and the top 5 are shown.
- What changes did you make from the starter logic
  - the starter had empty placeholders. I wrote the code to load the song file, score each song, rank them, and explain each result. I also added a readable terminal layout and tested eight different profiles, including ones built to trick it.

Avoid code here. Pretend you are explaining the idea to a friend who does not program.

---

## 4. Data  

Describe the dataset the model uses.  

Prompts:  

- How many songs are in the catalog
  - 16
- What genres or moods are represented
  - 13 genres and 12 moods. Lofi has 3 songs and pop has 2, and each of the other 11 genres has one. Moods range from happy, chill and intense to melancholic, nostalgic and serene.
- Did you add or remove data
  - the starter file had 10 songs. I added 6 new ones (hip hop, classical, country, r&b, metal, folk), all with genres and moods that weren't in the original
- Are there parts of musical taste missing in the dataset
  - Lyrics, language, and the era or culture of the music.
    How people actually listen: skips, replays, and playlists.
    Many genres, such as EDM, Latin, reggae and blues.

---

## 5. Strengths  

Where does your system seem to work well  

Prompts:  

- User types for which it gives reasonable results  
- Any patterns you think your scoring captures correctly  
- Cases where the recommendations matched your intuition  

---

## 6. Limitations and Bias 

One weakness I found is that exact genre and mood matches can override what the user asked for numerically. For a profile asking for folk, melancholic music at energy 0.90, 
the top result was Rainy Porch Letters, a song with energy 0.30, because the +3.0 for matching genre and mood outweighed its large energy gap. When I doubled the energy weight and halved the genre weight,
that song fell from first to fifth and Storm Runner took first, so the results moved closer to the requested energy but further from the stated genre and mood. 
The small catalog makes this worse: 11 of 13 genres have only one song, so a genre match often means the only song of that genre, and listeners with in-between tastes (only 2 of 16 songs have mid-level energy) have few good options.

Prompts:  

- Features it does not consider  
- Genres or moods that are underrepresented  
- Cases where the system overfits to one preference  
- Ways the scoring might unintentionally favor some users  

---

## 7. Evaluation  

How you checked whether the recommender behaved as expected. 

Prompts:  

- Which user profiles you tested 
  - Three standard ones (High-Energy Pop, Chill Lofi, Deep Intense Rock) and five adversarial ones (conflicting folk/melancholic with energy 0.9, unknown genre k-pop, acoustic metalhead, out-of-range energy 2.0, empty profile).
- What you looked for in the recommendations
  - Whether the top 5 matched each profile's genre, mood and energy, whether the lists differed clearly between profiles, and whether the scoring could be tricked or fail on bad input.
- What surprised you 
  -  Gym Hero and Concrete Crown showed up top 5 in  6/8 profiles. 
- Any simple tests or comparisons you ran
  - Compared pairs of profiles, such as pop vs. lofi (no overlap, mean energy 0.84 vs. 0.36) and pop vs. rock (valence separated the bright and dark songs).
  - Ran the two starter tests, which passed.


No need for numeric metrics unless you created some.

---

## 8. Future Work  

Ideas for how you would improve the model next.  

Prompts:  

- Additional features or preferences
  - Let users give several favorite genres or moods, and add "avoid" preferences like "no metal."
  - treat similar labels as partial matches
- Better ways to explain recommendations
  - group reasons by how much each one mattered, and say what kept a near-miss out, for example "close, but the energy was too high."
- Improving diversity among the top results
  - Re-rank so each pick adds something new, which would break up the filter bubble I saw in the Chill Lofi list.
- Handling more complex user tastes 
  - support multiple profiles per user (workout vs. study), with energy ranges instead of a single target number. Warn on bad input like an empty profile or out-of-range values instead of silently returning results.

---

## 9. Personal Reflection  

A few sentences about your experience.  
Building this showed me that a recommender is mostly a set of choices about what to measure and how much each thing counts. Changing a single weight, such as halving genre and doubling energy, reshuffled several rankings,
so the "algorithm" is really my opinion written as numbers. I expected the weird profiles to break the system, but the more surprising result was that nothing crashed and the output still looked confident. 
An empty profile returned five songs with no warning, and a song with energy 0.30 ranked first for someone who asked for 0.90. I also noticed a few songs, like Gym Hero, kept appearing for very different users, 
which made me think about how real apps can end up showing everyone the same safe picks. It changed how I see music apps like Spotify. A good recommendation isn't just a match to what I already like. 
It takes data about other listeners, variety, and a way to surface things I wouldn't have searched for, and my version has none of that. I'll also be more skeptical when an app seems to understand my taste, because what it really understands is only the features and the data it was given.


Prompts:  

- What you learned about recommender systems  
- Something unexpected or interesting you discovered  
- How this changed the way you think about music recommendation apps  
