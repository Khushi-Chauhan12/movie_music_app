import requests
import urllib3

from transformers import pipeline


# SSL warnings remove
urllib3.disable_warnings()


# AI Emotion Model
emotion = pipeline(
    "sentiment-analysis"
)


# TMDB API KEY
TMDB_API_KEY = "aa514df560d0c08bd863f38147fbdb17"


def recommend_all(query):

    try:

        # AI Mood Detection
        mood = emotion(query)

        print("Mood:", mood)

    except Exception as e:

        print("AI Error:", e)


    # =========================
    # MOVIES FROM INTERNET
    # =========================

    movies = []

    try:

        movie_url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={query}"

        movie_data = requests.get(
            movie_url,
            verify=False,
            timeout=10
        ).json()

        for m in movie_data.get("results", [])[:15]:

            if m.get("poster_path"):

                movies.append({

                    "name": m["title"],

                    "img": "https://image.tmdb.org/t/p/w500" + m["poster_path"]

                })

    except Exception as e:

        print("Movie Error:", e)


    # =========================
    # SONGS FROM INTERNET
    # =========================

    songs = []

    try:

        music_url = f"https://itunes.apple.com/search?term={query}&media=music&limit=15"

        music_data = requests.get(
            music_url,
            verify=False,
            timeout=10
        ).json()

        for s in music_data.get("results", []):

            songs.append({

                "name": s.get("trackName", "Unknown Song"),

                "img": s.get(
                    "artworkUrl100",
                    "https://via.placeholder.com/150"
                )

            })

    except Exception as e:

        print("Music Error:", e)


    # =========================
    # FALLBACK DATA
    # =========================

    if len(movies) == 0:

        movies = [

            {

                "name": "Interstellar",

                "img": "https://m.media-amazon.com/images/I/71n58M0aA-L._AC_SL1024_.jpg"

            },

            {

                "name": "Joker",

                "img": "https://m.media-amazon.com/images/I/71rzweKON9L._AC_SL1024_.jpg"

            }

        ]


    if len(songs) == 0:

        songs = [

            {

                "name": "Blinding Lights",

                "img": "https://upload.wikimedia.org/wikipedia/en/e/e6/The_Weeknd_-_Blinding_Lights.png"

            },

            {

                "name": "Shape of You",

                "img": "https://upload.wikimedia.org/wikipedia/en/4/45/Divide_cover.png"

            }

        ]


    return {

        "movies": movies,

        "songs": songs

    }