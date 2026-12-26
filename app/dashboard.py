
from pathlib import Path

import pandas as pd
import streamlit as st


def render_research_dashboard():
    st.header("📊 Research & Model Performance")

    st.caption(
        "Reported experimental results from the final project "
        "report, evaluated on 100 stratified MovieLens users."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("NDCG@10", "0.0386", "+39%")
    c2.metric("NDCG@5", "0.0319", "+110%")
    c3.metric("MRR", "0.0359", "+61%")
    c4.metric("Catalog Coverage", "0.0583", "+29%")

    st.divider()

    st.subheader("Ranking Quality Comparison")

    comparison = pd.DataFrame({
        "Metric": ["NDCG@10", "NDCG@5", "MRR"],
        "Hybrid": [0.0278, 0.0152, 0.0223],
        "LLM Reranking": [0.0386, 0.0319, 0.0359],
    }).set_index("Metric")

    st.bar_chart(
        comparison,
        color=["#777780", "#E50914"],
        stack=False,
    )

    st.subheader("🔬 Experimental Highlights")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Reranking Runs", "600")
    c2.metric("Final Fallback Rate", "0%")
    c3.metric("Grounding Checks", "49/50")
    c4.metric("Automated Tests", "61 passed")

    st.subheader("Recommendation Beyond Accuracy")

    c1, c2, c3 = st.columns(3)

    c1.metric("Novelty", "1.809", "+13.8%")
    c2.metric(
        "Average Popularity",
        "286.8",
        "-13.3%",
        delta_color="inverse",
    )
    c3.metric(
        "Genre Diversity",
        "0.554",
        "-14.8%",
    )

    st.divider()

    st.subheader("📈 Research Visualizations")

    root = Path(__file__).resolve().parents[1]
    plots = root / "artifacts" / "plots"

    figures = [
        ("Model Comparison", "model_comparison.png"),
        ("MF Training Curves", "mf_training_curves.png"),
        ("Hybrid Alpha Validation", "alpha_validation.png"),
        ("Head, Mid and Tail Analysis", "head_mid_tail.png"),
        ("LLM Rank Displacement", "llm_rank_displacement.png"),
        ("Quality vs. API Calls", "quality_vs_api_calls.png"),
    ]

    for start in range(0, len(figures), 2):
        columns = st.columns(2)

        for column, (title, filename) in zip(
            columns, figures[start:start + 2]
        ):
            with column:
                st.markdown(f"**{title}**")

                path = plots / filename

                if path.exists():
                    st.image(str(path))
                else:
                    st.caption("Visualization unavailable.")

    st.divider()

    st.subheader("Research Limitations")

    st.info(
        "The reported improvements are directional. "
        "The paired NDCG@10 confidence interval "
        "[-0.0132, 0.0348] includes zero, so statistical "
        "significance has not been established."
    )

    st.caption(
        "These are previously reported research results, "
        "not metrics calculated from the current demo session."
    )
