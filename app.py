"""
app.py
------
Project : AI Recommendation Logic — DecodeLabs Project 3
Run     : streamlit run app.py
"""

import streamlit as st
import os
from recommender import load_dataset, get_recommendations, get_all_skills

st.set_page_config(
    page_title="AI Recommendation Logic | DecodeLabs",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

:root {
    --bg:        #0a0e1a;
    --surface:   #111827;
    --surface2:  #1a2235;
    --border:    rgba(255,255,255,0.07);
    --accent:    #6ee7b7;
    --accent2:   #818cf8;
    --accent3:   #f472b6;
    --gold:      #fbbf24;
    --silver:    #94a3b8;
    --bronze:    #c084fc;
    --text:      #f1f5f9;
    --muted:     #64748b;
    --glow:      rgba(110,231,183,0.15);
}

* { box-sizing: border-box; margin: 0; padding: 0; }

html, body, .stApp {
    background: var(--bg) !important;
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}

/* ── hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 2rem 2rem !important; max-width: 100% !important; }

/* ── sidebar ── */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }
[data-testid="stSidebar"] .stRadio label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stTextArea label,
[data-testid="stSidebar"] .stSlider label { color: var(--muted) !important; font-size: .82rem !important; }

[data-testid="stSidebar"] .stMultiSelect > div > div {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
[data-testid="stSidebar"] .stTextArea textarea {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}
[data-testid="stSidebar"] .stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--glow) !important;
}

/* slider */
[data-testid="stSidebar"] .stSlider > div > div > div > div {
    background: var(--accent) !important;
}

/* run button */
[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 100%) !important;
    color: #0a0e1a !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: .95rem !important;
    padding: .75rem 1.5rem !important;
    width: 100% !important;
    cursor: pointer !important;
    letter-spacing: .03em;
    transition: transform .15s, box-shadow .15s !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(110,231,183,.35) !important;
}

/* warnings */
.stAlert { border-radius: 12px !important; }

/* ── hero banner ── */
.hero {
    position: relative;
    text-align: center;
    padding: 3.5rem 2rem 2.5rem;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background:
        radial-gradient(ellipse 60% 50% at 50% 0%, rgba(110,231,183,.12) 0%, transparent 70%),
        radial-gradient(ellipse 40% 30% at 80% 80%, rgba(129,140,248,.1) 0%, transparent 60%);
    pointer-events: none;
}
.hero-badge {
    display: inline-flex; align-items: center; gap: .5rem;
    background: rgba(110,231,183,.1);
    border: 1px solid rgba(110,231,183,.3);
    border-radius: 999px;
    padding: .35rem 1.1rem;
    font-size: .75rem; font-weight: 600; letter-spacing: .08em;
    color: var(--accent); text-transform: uppercase;
    margin-bottom: 1.4rem;
}
.hero-badge::before { content: '◉'; font-size: .6rem; }
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.4rem, 5vw, 4rem);
    font-weight: 800;
    line-height: 1.08;
    letter-spacing: -.02em;
    background: linear-gradient(135deg, #f1f5f9 30%, var(--accent) 70%, var(--accent2) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: .6rem;
}
.hero p {
    font-size: 1rem; color: var(--muted); letter-spacing: .01em;
}
.hero p span { color: var(--accent); font-weight: 500; }

/* ── stat pills ── */
.stats-row {
    display: flex; gap: .8rem; justify-content: center;
    flex-wrap: wrap; margin: 1.6rem 0 0;
}
.stat-pill {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: .55rem 1.2rem;
    text-align: center;
}
.stat-pill .val {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem; font-weight: 800;
    color: var(--accent);
}
.stat-pill .lbl { font-size: .72rem; color: var(--muted); margin-top: .1rem; }

/* ── divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border), transparent);
    margin: .5rem 0 1.8rem;
}

/* ── info box (empty state) ── */
.info-box {
    background: linear-gradient(135deg, var(--surface) 0%, var(--surface2) 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
}
.info-box h3 { font-family: 'Syne', sans-serif; font-size: 1.5rem; color: var(--accent); margin-bottom: .6rem; }
.info-box p  { color: var(--muted); font-size: .95rem; line-height: 1.6; }

/* ── role grid (empty state) ── */
.roles-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; }
.role-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: .85rem 1rem;
    transition: border-color .2s, transform .2s;
}
.role-card:hover { border-color: rgba(110,231,183,.3); transform: translateY(-2px); }
.role-card .role-name { font-family: 'Syne', sans-serif; font-size: .88rem; font-weight: 700; color: var(--text); margin-bottom: .3rem; }
.role-card .role-tags { font-size: .72rem; color: var(--muted); }

/* ── result cards ── */
.result-card {
    position: relative;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1rem;
    overflow: hidden;
    transition: transform .2s, box-shadow .2s;
}
.result-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 40px rgba(0,0,0,.4);
}
.result-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 3px;
    border-radius: 20px 20px 0 0;
}
.result-card.rank-1::before { background: linear-gradient(90deg, var(--gold), #f59e0b80); }
.result-card.rank-2::before { background: linear-gradient(90deg, var(--silver), #94a3b880); }
.result-card.rank-3::before { background: linear-gradient(90deg, var(--bronze), #c084fc80); }
.result-card.rank-other::before { background: var(--border); }

.card-glow-1 { box-shadow: 0 0 60px rgba(251,191,36,.06); }
.card-glow-2 { box-shadow: 0 0 60px rgba(148,163,184,.05); }
.card-glow-3 { box-shadow: 0 0 60px rgba(192,132,252,.06); }

.card-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1rem; }
.rank-num {
    font-family: 'Syne', sans-serif;
    font-size: .7rem; font-weight: 800; letter-spacing: .12em;
    text-transform: uppercase; color: var(--muted); margin-bottom: .2rem;
}
.job-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem; font-weight: 800; color: var(--text);
    line-height: 1.15;
}
.score-block { text-align: right; }
.score-pct {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem; font-weight: 800; line-height: 1;
}
.score-label { font-size: .7rem; color: var(--muted); margin-top: .1rem; }

/* score bar */
.bar-track {
    height: 6px; background: rgba(255,255,255,.06);
    border-radius: 999px; overflow: hidden; margin: .6rem 0 1.1rem;
}
.bar-fill {
    height: 100%; border-radius: 999px;
    transition: width 1s cubic-bezier(.4,0,.2,1);
}

/* skill chips */
.chips-row { display: flex; flex-wrap: wrap; gap: .35rem; margin-top: .2rem; }
.chip {
    display: inline-flex; align-items: center; gap: .3rem;
    background: rgba(255,255,255,.05);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 999px;
    padding: .28rem .75rem;
    font-size: .73rem; color: var(--muted);
}
.chip.hit {
    background: rgba(110,231,183,.1);
    border-color: rgba(110,231,183,.3);
    color: var(--accent); font-weight: 600;
}
.chip.hit::before { content: '✓ '; }

.match-meta { font-size: .78rem; color: var(--muted); margin-bottom: .6rem; }
.cosine-raw { font-size: .72rem; color: rgba(255,255,255,.2); margin-top: .8rem; font-family: 'Courier New', monospace; }

/* ── cold start ── */
.cold-start {
    background: linear-gradient(135deg, rgba(251,191,36,.08), rgba(245,158,11,.05));
    border: 1px solid rgba(251,191,36,.25);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    color: var(--gold);
}
.cold-start h3 { font-family: 'Syne', sans-serif; font-size: 1.2rem; margin-bottom: .4rem; }
.cold-start p { font-size: .88rem; color: #fde68a; }

/* ── sidebar decorations ── */
.sidebar-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem; font-weight: 800;
    color: var(--text) !important;
    margin-bottom: .2rem;
}
.sidebar-sub { font-size: .78rem; color: var(--muted) !important; line-height: 1.5; }
.sidebar-section { margin: 1.2rem 0 .4rem; font-size: .7rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); }
.step-pill {
    display: flex; align-items: flex-start; gap: .6rem;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: .55rem .8rem;
    margin: .35rem 0;
    font-size: .8rem; color: var(--text);
}
.step-num {
    flex-shrink: 0;
    width: 20px; height: 20px;
    background: rgba(110,231,183,.15);
    border-radius: 6px;
    font-family: 'Syne', sans-serif;
    font-size: .7rem; font-weight: 800; color: var(--accent);
    display: flex; align-items: center; justify-content: center;
}

/* skills entered */
.entered-chip {
    display: inline-block;
    background: rgba(129,140,248,.12);
    border: 1px solid rgba(129,140,248,.25);
    border-radius: 999px;
    padding: .25rem .7rem;
    font-size: .73rem; color: var(--accent2);
    margin: .2rem;
}

/* right column algo box */
.algo-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.2rem;
    margin-bottom: 1rem;
}
.algo-box h4 {
    font-family: 'Syne', sans-serif;
    font-size: .85rem; font-weight: 800;
    color: var(--accent); margin-bottom: .7rem;
    text-transform: uppercase; letter-spacing: .06em;
}
.algo-row { display: flex; gap: .6rem; margin-bottom: .5rem; }
.algo-icon { font-size: 1.1rem; flex-shrink: 0; }
.algo-text { font-size: .8rem; color: var(--muted); line-height: 1.5; }
.algo-text strong { color: var(--text); }

/* footer */
.footer {
    text-align: center;
    padding: 2.5rem 0 1.5rem;
    font-size: .75rem; color: rgba(255,255,255,.15);
    letter-spacing: .04em;
}
.footer span { color: var(--accent); }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    base = os.path.dirname(os.path.abspath(__file__))
    return load_dataset(os.path.join(base, "data", "raw_skills.csv"))

df         = load_data()
all_skills = get_all_skills(df)

# ── SIDEBAR ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-title">🎯 Your Skill Profile</p>', unsafe_allow_html=True)
    st.markdown('<p class="sidebar-sub">Enter your skills to find the best-matching career paths.</p>', unsafe_allow_html=True)
    st.markdown("---")

    method = st.radio("Input Method", ["🔽 Select from list", "✏️ Type manually"])

    user_skills_raw = []

    if method == "🔽 Select from list":
        selected = st.multiselect(
            "Pick your skills (min 3):",
            options=[s.replace("_", " ").title() for s in all_skills],
        )
        user_skills_raw = [s.replace(" ", "_").lower() for s in selected]
    else:
        raw = st.text_area(
            "Type skills (comma-separated):",
            placeholder="e.g. python, machine_learning, sql",
            height=100,
        )
        if raw.strip():
            user_skills_raw = [s.strip().replace(" ", "_").lower()
                               for s in raw.split(",") if s.strip()]

    st.markdown("---")
    top_n = st.slider("Top N Recommendations", 1, 10, 3)
    st.markdown("---")

    if user_skills_raw:
        chips_html = "".join(
            f'<span class="entered-chip">{s.replace("_"," ").title()}</span>'
            for s in user_skills_raw
        )
        st.markdown(f'<div style="margin-bottom:.6rem;">{chips_html}</div>', unsafe_allow_html=True)

    run_btn = st.button("⚡ Get Recommendations", type="primary", use_container_width=True)

    st.markdown('<p class="sidebar-section">Pipeline</p>', unsafe_allow_html=True)
    for num, label, desc in [
        ("1","Ingestion","Capture user skills"),
        ("2","TF-IDF","Vectorize skill profiles"),
        ("3","Cosine","Score all roles"),
        ("4","Top-N","Return best matches"),
    ]:
        st.markdown(f"""
        <div class="step-pill">
            <div class="step-num">{num}</div>
            <div><strong>{label}</strong> — {desc}</div>
        </div>""", unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
    <div class="hero-badge">DecodeLabs &nbsp;·&nbsp; Project 3 &nbsp;·&nbsp; Batch 2026</div>
    <h1>AI Recommendation Logic</h1>
    <p>
        <span>Content-Based Filtering</span> &nbsp;|&nbsp;
        TF-IDF Vectorization &nbsp;|&nbsp;
        Cosine Similarity
    </p>
    <div class="stats-row">
        <div class="stat-pill"><div class="val">{len(df)}</div><div class="lbl">Job Roles</div></div>
        <div class="stat-pill"><div class="val">{len(all_skills)}</div><div class="lbl">Unique Skills</div></div>
        <div class="stat-pill"><div class="val">{round(df['skill_list'].apply(len).mean(),1)}</div><div class="lbl">Avg Skills/Role</div></div>
        <div class="stat-pill"><div class="val">TF-IDF</div><div class="lbl">Algorithm</div></div>
    </div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

# ── MAIN COLUMNS ─────────────────────────────────────────────
col_main, col_side = st.columns([3, 1], gap="large")

RANK_EMOJI  = ["🥇","🥈","🥉"] + ["🏅"]*10
RANK_CLASS  = ["rank-1","rank-2","rank-3"] + ["rank-other"]*10
RANK_GLOW   = ["card-glow-1","card-glow-2","card-glow-3"] + [""]*10
RANK_COLOR  = ["#fbbf24","#94a3b8","#c084fc"] + ["#6ee7b7"]*10
RANK_GRAD   = [
    "linear-gradient(90deg,#fbbf24,#f59e0b)",
    "linear-gradient(90deg,#94a3b8,#64748b)",
    "linear-gradient(90deg,#c084fc,#a855f7)",
] + ["linear-gradient(90deg,#6ee7b7,#34d399)"]*10

with col_main:
    if run_btn or user_skills_raw:
        if len(user_skills_raw) < 3:
            st.warning("⚠️ Please enter **at least 3 skills** for accurate matching.")
        else:
            with st.spinner("Running similarity engine..."):
                results, cold_start = get_recommendations(user_skills_raw, df, top_n=top_n)

            if cold_start:
                st.markdown("""
                <div class="cold-start">
                    <h3>❄️ Cold Start Detected</h3>
                    <p>None of your skills matched the vocabulary. Check spelling or use the dropdown.</p>
                </div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="margin-bottom:1.2rem;">
                    <p style="font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:700;color:var(--text);">
                        Top {len(results)} Career Matches
                    </p>
                    <p style="font-size:.82rem;color:var(--muted);">
                        Based on {len(user_skills_raw)} skills · Ranked by cosine similarity
                    </p>
                </div>""", unsafe_allow_html=True)

                for i, res in enumerate(results):
                    pct        = res['percentage']
                    color      = RANK_COLOR[i]
                    grad       = RANK_GRAD[i]
                    matched_s  = set(res['matched_skills'])

                    chips_html = "".join(
                        f'<span class="chip hit">{s.replace("_"," ").title()}</span>'
                        if s in matched_s else
                        f'<span class="chip">{s.replace("_"," ").title()}</span>'
                        for s in res['skills']
                    )

                    st.markdown(f"""
                    <div class="result-card {RANK_CLASS[i]} {RANK_GLOW[i]}">
                        <div class="card-top">
                            <div>
                                <div class="rank-num">{RANK_EMOJI[i]} Rank #{i+1}</div>
                                <div class="job-title">{res['job_role']}</div>
                            </div>
                            <div class="score-block">
                                <div class="score-pct" style="color:{color};">{pct}%</div>
                                <div class="score-label">match score</div>
                            </div>
                        </div>
                        <div class="bar-track">
                            <div class="bar-fill" style="width:{pct}%;background:{grad};"></div>
                        </div>
                        <p class="match-meta">✓ {len(res['matched_skills'])} of your skills matched</p>
                        <div class="chips-row">{chips_html}</div>
                        <div class="cosine-raw">cosine score: {res['score']}</div>
                    </div>
                    """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="info-box">
            <div style="font-size:2.5rem;margin-bottom:.8rem;">🎯</div>
            <h3>Enter your skills in the sidebar</h3>
            <p>Select or type at least <strong>3 skills</strong>, then click<br>
            <strong>Get Recommendations</strong> to see AI-matched career paths.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <p style="font-family:'Syne',sans-serif;font-size:.85rem;font-weight:700;
           letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:.8rem;">
            Available Job Roles
        </p>
        """, unsafe_allow_html=True)

        roles = df['job_role'].tolist()
        cards_html = '<div class="roles-grid">'
        for role in roles:
            row  = df[df['job_role'] == role].iloc[0]
            tags = ", ".join(s.replace("_"," ").title() for s in row['skill_list'][:3])
            cards_html += f"""
            <div class="role-card">
                <div class="role-name">{role}</div>
                <div class="role-tags">{tags}…</div>
            </div>"""
        cards_html += '</div>'
        st.markdown(cards_html, unsafe_allow_html=True)


with col_side:
    st.markdown("""
    <div class="algo-box">
        <h4>Algorithm</h4>
        <div class="algo-row">
            <div class="algo-icon">📐</div>
            <div class="algo-text"><strong>TF-IDF Weighting</strong><br>
            Scores each skill by its frequency in a role vs. its rarity across all roles.</div>
        </div>
        <div class="algo-row">
            <div class="algo-icon">📐</div>
            <div class="algo-text"><strong>Cosine Similarity</strong><br>
            Measures angular alignment of user vector vs. role vector. Range: 0 → 1.</div>
        </div>
        <div class="algo-row">
            <div class="algo-icon">🛡</div>
            <div class="algo-text"><strong>Cold Start Guard</strong><br>
            Detects zero vectors and alerts the user instead of returning empty results.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="algo-box">
        <h4>Pipeline Steps</h4>
    """, unsafe_allow_html=True)

    for num, step, desc in [
        ("1","Ingestion","Capture ≥ 3 user skills"),
        ("2","Vectorise","TF-IDF weight mapping"),
        ("3","Score","Cosine similarity"),
        ("4","Sort","Descending rank order"),
        ("5","Filter",f"Top-N output list"),
    ]:
        st.markdown(f"""
        <div style="display:flex;gap:.6rem;align-items:flex-start;margin-bottom:.55rem;">
            <div class="step-num">{num}</div>
            <div style="font-size:.78rem;color:var(--muted);line-height:1.4;">
                <strong style="color:var(--text);">{step}</strong><br>{desc}
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ── FOOTER ───────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    DecodeLabs &nbsp;·&nbsp; <span>Project 3: AI Recommendation Logic</span> &nbsp;·&nbsp; Batch 2026
</div>
""", unsafe_allow_html=True)