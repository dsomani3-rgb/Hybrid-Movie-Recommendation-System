
"""Intelligent TMDB poster integration for CineAI."""

import os
import re
import unicodedata
from pathlib import Path
from difflib import SequenceMatcher

import streamlit as st
from dotenv import load_dotenv

from movie_recommender.tmdb import (
    TMDBClient,
    parse_movielens_title,
)

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"


def normalize_title(title):
    """Normalize titles for reliable comparison."""

    title = unicodedata.normalize("NFKD", str(title))
    title = "".join(
        c for c in title
        if not unicodedata.combining(c)
    )

    title = title.casefold()
    title = re.sub(r"[^\w\s]", " ", title)
    return " ".join(title.split())


def title_similarity(first, second):
    """Calculate normalized title similarity."""

    return SequenceMatcher(
        None,
        normalize_title(first),
        normalize_title(second),
    ).ratio()


@st.cache_data(ttl=86400, show_spinner=False)
def get_movie_poster(title, year=None):
    """Find and cache the most reliable movie poster."""

    api_key = os.getenv("TMDB_API_KEY", "").strip()

    if not api_key:
        return None

    try:
        parsed = parse_movielens_title(title, year)

        search_titles = [parsed.primary_title]

        if parsed.alternate_title:
            search_titles.append(parsed.alternate_title)

        candidates = {}

        with TMDBClient(
            api_key=api_key,
            timeout=5.0,
            max_retries=0,
        ) as client:

            for search_title in search_titles:

                queries = []

                if parsed.year:
                    queries.append({
                        "query": search_title,
                        "year": parsed.year,
                    })

                queries.append({
                    "query": search_title,
                })

                for params in queries:
                    try:
                        response = client._get(
                            "/search/movie",
                            params,
                        )

                        for movie in response.json().get(
                            "results", []
                        ):
                            candidates[movie["id"]] = movie

                    except Exception:
                        continue

        best_poster = None
        best_score = -1

        for movie in candidates.values():

            poster = movie.get("poster_path")

            if not poster:
                continue

            if not re.fullmatch(
                r"/[A-Za-z0-9_.-]+\.(jpg|jpeg|png|webp)",
                poster,
                re.IGNORECASE,
            ):
                continue

            candidate_titles = [
                movie.get("title", ""),
                movie.get("original_title", ""),
            ]

            similarity = max(
                title_similarity(a, b)
                for a in search_titles
                for b in candidate_titles
            )

            release = str(
                movie.get("release_date") or ""
            )[:4]

            year_score = 0

            if parsed.year:

                if not release.isdigit():
                    continue

                difference = abs(
                    int(release) - parsed.year
                )

                if difference == 0:
                    if similarity < 0.90:
                        continue
                    year_score = 0.30

                elif difference == 1:
                    if similarity < 0.98:
                        continue
                    year_score = 0.15

                else:
                    continue

            elif similarity < 0.98:
                continue

            score = similarity + year_score

            if score > best_score:
                best_score = score
                best_poster = poster

        if best_poster:
            return f"{TMDB_IMAGE_BASE}{best_poster}"

    except Exception:
        return None

    return None


def render_poster(title, year=None):
    """Display a movie poster or cinematic fallback."""

    poster_url = get_movie_poster(title, year)

    if poster_url:
        st.image(poster_url, width="stretch")

    else:
        st.markdown(
            """
            <div style="
                background: linear-gradient(
                    145deg, #25252D, #141419
                );
                aspect-ratio: 2 / 3;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                border: 1px solid #35353D;
                border-radius: 12px;
                color: #A9A9B3;
            ">
                <div style="font-size: 65px;">🎬</div>
                <div style="font-weight: 600;">
                    CINEAI
                </div>
                <div style="font-size: 13px;">
                    Poster unavailable
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
