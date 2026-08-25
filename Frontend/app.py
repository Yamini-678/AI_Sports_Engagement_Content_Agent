import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="StapuBox Sports AI Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    * {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Background & Container */
    .stApp {
        background: radial-gradient(circle at 10% 20%, rgba(118, 75, 162, 0.08) 0%, rgba(102, 126, 234, 0.03) 90.2%);
    }

    /* Header Banner */
    .hero-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(118, 75, 162, 0.25);
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        margin: 0;
    }
    .hero-sub {
        font-size: 1.05rem;
        opacity: 0.9;
        margin-top: 6px;
        margin-bottom: 0;
    }

    /* Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.85);
        border: 1px solid rgba(226, 232, 240, 0.8);
        border-radius: 18px;
        padding: 1.6rem;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 24px rgba(149, 157, 165, 0.08);
        margin-bottom: 1.2rem;
    }

    /* Option Badges */
    .option-card {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 0.9rem 1.2rem;
        margin-bottom: 0.7rem;
        font-weight: 500;
        color: #1e293b;
        transition: all 0.2s ease;
        display: flex;
        align-items: center;
    }
    .option-badge {
        background: #667eea;
        color: white;
        width: 26px;
        height: 26px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.82rem;
        font-weight: 700;
        margin-right: 12px;
        flex-shrink: 0;
    }

    /* Answer Box */
    .answer-box {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(5, 150, 105, 0.12) 100%);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 14px;
        padding: 1.2rem;
        margin-top: 1rem;
    }

    /* Tag Chips */
    .chip {
        display: inline-block;
        padding: 4px 12px;
        font-size: 0.78rem;
        font-weight: 700;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-right: 6px;
    }
    .chip-sport { background: #ede9fe; color: #6d28d9; }
    .chip-diff { background: #fee2e2; color: #b91c1c; }
    .chip-type { background: #dbeafe; color: #1d4ed8; }

    /* Sources List */
    .source-item {
        background: #f8fafc;
        border: 1px solid #f1f5f9;
        border-radius: 10px;
        padding: 0.6rem 0.9rem;
        margin-top: 0.5rem;
        font-size: 0.9rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-container">
        <h1 class="hero-title">⚡ StapuBox Sports AI Studio</h1>
        <p class="hero-sub">Autonomous engagement & quiz generation pipeline powered by live search & historical models.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("### ⚙️ Engine Parameters")
    
    sport = st.selectbox(
        "Sport Discipline",
        ["Cricket", "Football", "Tennis", "Basketball", "Formula 1", "Badminton"],
        index=0,
    )

    content_type = st.selectbox(
        "Format Engine",
        ["mcq", "true_false", "poll", "fill_blank", "guess_number"],
        format_func=lambda x: {
            "mcq": "🎯 Multiple Choice (MCQ)",
            "true_false": "⚖️ True / False",
            "poll": "📊 Interactive Poll",
            "fill_blank": "✏️ Fill in the Blank",
            "guess_number": "🔢 Number Guess Challenge",
        }.get(x, x),
    )

    difficulty = st.select_slider(
        "Complexity Level",
        options=["easy", "medium", "hard"],
        value="medium",
        format_func=lambda x: x.capitalize(),
    )

    st.markdown("---")
    st.markdown("### 🌐 Data Ingestion")
    recent = st.toggle("Enable Live Web Context", value=False, help="Injects real-time match data & current sports news.")

    st.caption("v2.4 Engine • StapuBox AI Pipelines")

col_input, col_meta = st.columns([2.2, 1], gap="large")

with col_input:
    st.markdown("#### 🎯 Content Prompt")
    topic = st.text_input(
        "Target Subject / Event / Athlete",
        placeholder="e.g., ICC ODI World Cup 2023 Final, Lionel Messi Copa America, Wimbledon Records",
        label_visibility="collapsed",
    )

with col_meta:
    st.markdown("#### 🚀 Action")
    generate = st.button("Generate Engagement Unit", use_container_width=True, type="primary")

if generate:
    if not topic.strip():
        st.warning("⚠️ Please provide a sports topic or fixture before triggering generation.")
    else:
        payload = {
            "sport": sport,
            "topic": topic.strip(),
            "content_type": content_type,
            "difficulty": difficulty,
            "recent": recent,
        }

        try:
            with st.spinner("🤖 AI Synthesizer active... querying domain knowledge & structuring responses..."):
                response = requests.post(f"{API_URL}/generate", json=payload, timeout=60)
            
            data = response.json()

            if data.get("status") == "success":
                item = data.get("item", {})
                sources = data.get("sources", [])

                st.markdown("---")
                
                st.markdown(
                    f"""
                    <div>
                        <span class="chip chip-sport">⚽ {sport}</span>
                        <span class="chip chip-type">📋 {content_type.upper()}</span>
                        <span class="chip chip-diff">🔥 {difficulty.upper()}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                col_res, col_extra = st.columns([2, 1], gap="medium")

                with col_res:
                    st.markdown(
                        f"""
                        <div class="glass-card">
                            <p style="color: #64748b; font-size: 0.85rem; font-weight: 700; text-transform: uppercase; margin-bottom: 6px;">Generated Prompt</p>
                            <h3 style="margin-top: 0; color: #0f172a; font-weight: 700;">{item.get('question', 'Prompt Not Returned')}</h3>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    options = item.get("options", [])
                    if options:
                        st.markdown("**Selectable Choices:**")
                        for idx, opt in enumerate(options, start=1):
                            st.markdown(
                                f"""
                                <div class="option-card">
                                    <span class="option-badge">{idx}</span>
                                    <span>{opt}</span>
                                </div>
                                """,
                                unsafe_allow_html=True,
                            )

                    if item.get("correct_answer") or item.get("explanation"):
                        st.markdown(
                            f"""
                            <div class="answer-box">
                                <div style="font-weight: 700; color: #065f46; font-size: 1rem; margin-bottom: 4px;">
                                    ✅ Correct Solution: {item.get('correct_answer', 'N/A')}
                                </div>
                                <div style="color: #047857; font-size: 0.92rem; line-height: 1.5;">
                                    <strong>Context:</strong> {item.get('explanation', 'No detailed context returned.')}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                with col_extra:
                    st.markdown(
                        """
                        <div class="glass-card">
                            <h4 style="margin: 0 0 10px 0; font-weight: 700; color: #1e293b;">🔍 Ground Truth & Sources</h4>
                        """,
                        unsafe_allow_html=True,
                    )
                    
                    if sources:
                        for s in sources:
                            s_title = s.get("title", "Reference Link")
                            s_url = s.get("url")
                            if s_url:
                                st.markdown(f"<div class='source-item'>🔗 <a href='{s_url}' target='_blank' style='color:#4f46e5; text-decoration:none; font-weight:600;'>{s_title}</a></div>", unsafe_allow_html=True)
                            else:
                                st.markdown(f"<div class='source-item'>📄 {s_title}</div>", unsafe_allow_html=True)
                    else:
                        st.caption("Generated using internal parametric knowledge weights.")
                    
                    st.markdown("</div>", unsafe_allow_html=True)

            else:
                st.error(f"❌ Backend Error: {data.get('message', 'Failed to generate content.')}")

        except requests.exceptions.ConnectionError:
            st.error("🔌 **Connection Failed**: Unable to reach the FastAPI endpoint at `127.0.0.1:8000`. Ensure your backend server (`uvicorn main:app --reload`) is running.")
        except Exception as e:
            st.error(f"⚠️ **Unexpected Error**: {str(e)}")