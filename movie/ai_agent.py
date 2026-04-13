from phi.agent import Agent
from phi.model.groq import Groq
import os

api_key = os.getenv("GROQ_API_KEY")


def get_movie_recommendations(watchlist, mood):
    # Extract titles from DB
    movie_titles = [movie.title for movie in watchlist]

    # 🔥 Strong prompt (very important)
    prompt = f"""
    User mood: {mood}

    User watchlist:
    {movie_titles}

    Task:
    Suggest exactly 5 movies.

    Rules:
    - Prefer movies from watchlist if and only if they satisfies user mood
    - If not enough, suggest popular movies
    - ONLY return movie names
    - Separate by commas
    - NO explanation
    - NO extra text

    """

    # Create AI agent
    agent = Agent(
        model=Groq(
            id="llama-3.1-8b-instant",
            api_key=api_key
        )
    )

    response = agent.run(prompt)

    # 🔥 SAFE extraction
    try:
        text = response.content
    except:
        text = str(response)

    # 🔥 CLEANING (important)
    text = text.replace("\n", "")
    text = text.replace("[", "").replace("]", "")
    text = text.replace('"', "").replace("'", "")

    return text.strip()