
import streamlit as st
from pathlib import Path
from posters import render_poster

def apply_cinematic_theme():
    st.markdown(
        """
        <style>
        .stApp {
            background: #0B0B0F;
        }

        .block-container {
            max-width: 1400px;
            padding-top: 2.5rem;
            padding-bottom: 3rem;
        }

        [data-testid="stSidebar"] {
            background: #141419;
            border-right: 1px solid #292930;
        }

        h1, h2, h3 {
            font-weight: 700 !important;
            letter-spacing: -0.5px;
        }

        .stButton > button {
            background: #E50914;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            padding: 0.65rem 1.2rem;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            background: #B20710;
            color: white;
            transform: translateY(-1px);
        }

        [data-testid="stMetric"] {
            background: #19191F;
            border: 1px solid #292930;
            border-radius: 12px;
            padding: 20px;
        }

        [data-testid="stDataFrame"] {
            border: 1px solid #292930;
            border-radius: 12px;
            overflow: hidden;
        }

        .cine-hero {
            background: linear-gradient(
                115deg, #35080D, #19191F 60%, #101014
            );
            border: 1px solid #442026;
            border-radius: 20px;
            padding: 40px;
            margin-bottom: 25px;
        }

        .cine-brand {
            color: #FF303B;
            font-size: 30px;
            font-weight: 900;
            letter-spacing: 5px;
        }

        .cine-headline {
            color: #FFFFFF;
            font-size: 40px;
            font-weight: 800;
            line-height: 1.2;
            margin: 18px 0;
        }

        .cine-subtitle {
            color: #B9B9C3;
            font-size: 16px;
            line-height: 1.6;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero():
    st.markdown(
        """
        <div class="cine-hero">
            <div class="cine-brand">CINEAI</div>
            <div class="cine-headline">
                Your next favorite movie starts here.
            </div>
            <div class="cine-subtitle">
                Discover movies through intelligent recommendations,
                machine learning, and explainable AI.
                <br>
                Powered by MovieLens 100K, PyTorch,
                and optional LLM reranking.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_dataset_metrics():
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Movie Ratings", "100K")
    col2.metric("Movies", "1,682")
    col3.metric("Dataset Users", "943")
    col4.metric("Eligible Users", "938")


def render_movie_cards(rows):
    import pandas as pd
    from html import escape

    st.markdown("### 🍿 Discover your next movie")
    st.caption("Ranked recommendations based on the selected model.")

    def format_score(value):
        if value is None or pd.isna(value):
            return "N/A"
        return f"{float(value):.4f}"

    for start in range(0, len(rows), 3):
        columns = st.columns(3)

        for column, movie in zip(columns, rows[start:start + 3]):
            title = escape(str(movie.get("title", "")))
            year = escape(str(movie.get("year", "")))
            genres = escape(
                str(movie.get("genres", "")).replace("|", " · ")
            )
            rank = escape(str(movie.get("rank", "")))
            score = format_score(movie.get("score"))
            mf = format_score(movie.get("mf_score"))
            content = format_score(movie.get("content_score"))
            popularity = format_score(movie.get("popularity_score"))

            with column:

                # Display actual movie poster
                render_poster(
                    str(movie.get("title", "")),
                    movie.get("year")
                )

                # Display movie information and scores
                st.markdown(
                    f"""
                    <div style="
                        background: linear-gradient(
                            145deg, #25252D, #141419
                        );
                        border: 1px solid #35353D;
                        border-radius: 16px;
                        padding: 22px;
                        min-height: 290px;
                        margin-bottom: 15px;
                        border-top: 3px solid #E50914;
                    ">
                        <div style="
                            color: #FF303B;
                            font-size: 15px;
                            font-weight: 800;
                        ">
                            🎬 RANK #{rank}
                        </div>
                        <div style="
                            font-size: 21px;
                            font-weight: 750;
                            color: white;
                            margin: 15px 0 8px;
                        ">
                            {title}
                        </div>
                        <div style="
                            color: #A9A9B3;
                            font-size: 13px;
                        ">
                            {year} · {genres}
                        </div>
                        <hr style="border-color: #35353D;">
                        <div style="color: #A9A9B3;">
                            Ranking score
                        </div>
                        <div style="
                            color: #65D68A;
                            font-size: 28px;
                            font-weight: 800;
                        ">
                            {score}
                        </div>
                        <div style="
                            font-size: 12px;
                            color: #B9B9C3;
                            margin-top: 12px;
                            line-height: 1.8;
                        ">
                            Matrix factorization: {mf}<br>
                            Content similarity: {content}<br>
                            Popularity score: {popularity}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        # Official TMDB attribution
    st.divider()

    logo_path = Path(__file__).parent / "assets" / "tmdb-logo.svg"

    if logo_path.is_file():
        st.image(str(logo_path), width=120)

    st.caption(
        "This product uses the TMDB API but is not "
        "endorsed or certified by TMDB."
    )
