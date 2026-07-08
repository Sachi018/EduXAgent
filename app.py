import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from io import BytesIO
from textwrap import dedent

from utils.ai_mentor import ask_ai_mentor
from models.predict_learning_level import predict_learning_level

from agents.learner_agent import LearnerAgent
from agents.skill_gap_agent import SkillGapAgent
from agents.career_agent import CareerAgent
from agents.learning_path_agent import LearningPathAgent
from agents.explanation_agent import ExplanationAgent
from agents.roadmap_agent import RoadmapAgent
from agents.career_recommendation_agent import CareerRecommendationAgent
from agents.career_match_agent import CareerMatchAgent
from agents.project_agent import ProjectAgent
from agents.whitebox_explanation_agent import WhiteBoxExplanationAgent
from agents.confidence_agent import ConfidenceAgent
from database import (
    create_database,
    register_user,
    login_user,
    save_recommendation,
    fetch_recommendations
)
# --------------------------------
# Agent Objects
# --------------------------------

learner_agent = LearnerAgent()
skill_gap_agent = SkillGapAgent()
career_agent = CareerAgent()
learning_path_agent = LearningPathAgent()
explanation_agent = ExplanationAgent()
roadmap_agent = RoadmapAgent()
career_recommendation_agent = CareerRecommendationAgent()
career_match_agent = CareerMatchAgent()
project_agent = ProjectAgent()
whitebox_explanation_agent = WhiteBoxExplanationAgent()
confidence_agent = ConfidenceAgent()
create_database()

if "generated" not in st.session_state:
    st.session_state.generated = False

if "dashboard_section" not in st.session_state:
    st.session_state.dashboard_section = "📊 Analysis"

if "show_ai_mentor" not in st.session_state:
    st.session_state.show_ai_mentor = False

# --------------------------------
# Authentication Session State
# --------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_name" not in st.session_state:
    st.session_state.user_name = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None

if "auth_page" not in st.session_state:
    st.session_state.auth_page = "login"

# --------------------------------
# Page Settings
# --------------------------------

st.set_page_config(
    page_title="EduXAgent",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------

# --------------------------------
# Theme State + Modern UI Styling
# --------------------------------

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

if st.session_state.dark_mode:
    bg_color = "#0F172A"
    card_color = "#1E293B"
    text_color = "#F8FAFC"
    sub_text = "#CBD5E1"
    primary = "#0EA5E9"
    secondary = "#8B5CF6"
    soft_bg = "rgba(14,165,233,0.14)"
    page_bg = "linear-gradient(135deg,#0F172A,#111827)"
else:
    bg_color = "#EEF8FF"
    card_color = "#FFFFFF"
    text_color = "#0F172A"
    sub_text = "#475569"
    primary = "#0284C7"
    secondary = "#14B8A6"
    soft_bg = "rgba(20,184,166,0.12)"
    page_bg = "linear-gradient(135deg,#EEF8FF,#F8FCFF)"

st.markdown(
    f"""
    <style>

    .stApp {{
        background: {page_bg};
        color: {text_color};
    }}

    .block-container {{
        padding-top: 2rem !important;
        padding-left: 2.2rem;
        padding-right: 2.2rem;
        max-width: 1500px;
    }}

    header[data-testid="stHeader"] {{
        background: transparent;
    }}

    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {primary}, {secondary});
        width: 285px !important;
        min-width: 285px !important;
    }}

    section[data-testid="stSidebar"] * {{
        color: white !important;
        font-weight: 650;
    }}

    section[data-testid="stSidebar"] input,
    section[data-testid="stSidebar"] textarea,
    section[data-testid="stSidebar"] select,
    section[data-testid="stSidebar"] div[data-baseweb="select"] *,
    section[data-testid="stSidebar"] div[data-baseweb="popover"] * {{
        color: #111827 !important;
    }}

    section[data-testid="stSidebar"] div[data-baseweb="select"] {{
        background-color: white !important;
        border-radius: 12px !important;
    }}

    .fresh-navbar {{
        width: 100%;
        background: linear-gradient(90deg, #0B5C91, {primary});
        color: white;
        border-radius: 0 0 20px 20px;
        padding: 18px 28px;
        box-shadow: 0 10px 30px rgba(2,132,199,0.28);
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 24px;
    }}

    .fresh-brand {{
        font-size: 32px;
        font-weight: 950;
        letter-spacing: -0.8px;
        color: white !important;
    }}

    .fresh-menu {{
        display:flex;
        align-items:center;
        gap:22px;
        font-size:15px;
        font-weight:800;
        color:white !important;
    }}

    .fresh-pill {{
        background: rgba(255,255,255,0.16);
        border: 1px solid rgba(255,255,255,0.25);
        padding: 10px 14px;
        border-radius: 14px;
        color:white !important;
    }}

    .landing-hero {{
        min-height: 430px;
        border-radius: 28px;
        padding: 48px;
        background:
            linear-gradient(90deg, rgba(15,23,42,0.78), rgba(15,23,42,0.25)),
            linear-gradient(135deg, {primary}, {secondary});
        color: white;
        display:grid;
        grid-template-columns: 1.15fr 0.85fr;
        gap: 34px;
        align-items:center;
        box-shadow: 0 16px 42px rgba(15,23,42,0.22);
        margin-bottom: 26px;
        overflow: hidden;
        position: relative;
    }}

    .landing-hero:after {{
        content:"";
        position:absolute;
        width:260px;
        height:260px;
        border-radius:50%;
        background: rgba(255,255,255,0.12);
        right:-70px;
        top:-70px;
    }}

    .hero-badge {{
        display:inline-block;
        background: rgba(255,255,255,0.16);
        border: 1px solid rgba(255,255,255,0.25);
        padding:10px 16px;
        border-radius: 999px;
        font-size: 15px;
        font-weight: 800;
        margin-bottom: 18px;
        color:white !important;
    }}

    .landing-title {{
        font-size: 46px;
        line-height: 1.08;
        font-weight: 950;
        letter-spacing: -1.6px;
        color:white !important;
        margin-bottom: 18px;
    }}

    .landing-text {{
        font-size: 19px;
        line-height: 1.7;
        max-width: 680px;
        color: rgba(255,255,255,0.88) !important;
        margin-bottom: 24px;
    }}

    .hero-visual-card {{
        background: rgba(255,255,255,0.94);
        border-radius: 28px;
        padding: 34px;
        min-height: 300px;
        box-shadow: 0 18px 45px rgba(0,0,0,0.22);
        display:flex;
        align-items:center;
        justify-content:center;
        flex-direction:column;
        color:#0F172A;
        transition: transform .25s ease, box-shadow .25s ease;
        position: relative;
        z-index: 2;
    }}

    .hero-visual-card:hover {{
        transform: translateY(-7px) scale(1.02);
        box-shadow: 0 26px 55px rgba(0,0,0,0.28);
    }}

    .hero-visual-icon {{
        font-size: 96px;
        margin-bottom: 12px;
    }}

    .section-title {{
        font-size: 28px;
        font-weight: 950;
        color: {text_color};
        margin: 14px 0 18px 0;
    }}

    .glass-card,
    .feature-card,
    .module-card,
    .course-card,
    .roadmap-card,
    .project-card,
    .stat-card {{
        background: {card_color};
        color: {text_color};
        border-radius: 22px;
        border: 1px solid rgba(148,163,184,0.22);
        box-shadow: 0 10px 26px rgba(15,23,42,0.10);
        transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
    }}

    .feature-card {{
        padding: 28px;
        text-align: center;
        min-height: 148px;
    }}

    .module-card {{
        padding: 20px 12px;
        text-align: center;
        min-height: 122px;
    }}

    .glass-card:hover,
    .feature-card:hover,
    .module-card:hover,
    .course-card:hover,
    .roadmap-card:hover,
    .project-card:hover,
    .stat-card:hover {{
        transform: translateY(-7px) scale(1.018);
        box-shadow: 0 18px 42px rgba(15,23,42,0.18);
        border-color: {primary};
    }}

    .module-icon {{
        font-size: 42px;
        margin-bottom: 10px;
    }}

    .stat-card {{
        padding: 24px;
        min-height: 130px;
        border-left: 6px solid {primary};
    }}

    .stat-label {{
        font-size: 14px;
        font-weight: 850;
        color: {sub_text} !important;
        margin-bottom: 10px;
    }}

    .stat-value {{
        font-size: 34px;
        font-weight: 950;
        color: {text_color} !important;
    }}

    .course-card {{
        padding: 22px;
        margin-bottom: 14px;
        border-left: 7px solid {primary};
        background: linear-gradient(135deg, rgba(79,70,229,0.10), rgba(14,165,233,0.10));
    }}

    .roadmap-card {{
        padding: 20px;
        margin-bottom: 14px;
        border-left: 7px solid {secondary};
    }}

    .project-card {{
        padding: 26px;
        min-height: 145px;
        text-align:center;
        border-top: 6px solid {secondary};
    }}

    .nav-help-card {{
        padding: 16px;
        border-radius: 18px;
        background: {card_color};
        box-shadow: 0 8px 20px rgba(15,23,42,0.08);
        border: 1px solid rgba(148,163,184,0.22);
        min-height: 110px;
    }}

    .stButton > button {{
        border-radius: 14px;
        height: 3.05rem;
        font-weight: 900;
        border: none;
        background: linear-gradient(90deg, {primary}, {secondary});
        color: white !important;
        box-shadow: 0 10px 22px rgba(2,132,199,0.27);
        transition: transform 0.18s ease, box-shadow 0.18s ease, filter 0.18s ease;
    }}

    .stButton > button:hover {{
        transform: translateY(-3px) scale(1.015);
        box-shadow: 0 16px 32px rgba(2,132,199,0.35);
        filter: brightness(1.06);
        color: white !important;
    }}

    .stButton > button:active {{
        transform: scale(0.96);
    }}

    div[data-testid="stRadio"] label {{
        background: {card_color};
        border-radius: 15px;
        padding: 12px 16px;
        margin-right: 8px;
        border: 1px solid rgba(148,163,184,0.25);
        box-shadow: 0 6px 16px rgba(15,23,42,0.07);
        transition: transform .18s ease, box-shadow .18s ease;
    }}

    div[data-testid="stRadio"] label:hover {{
        transform: translateY(-3px);
        box-shadow: 0 12px 22px rgba(15,23,42,0.12);
    }}

    div[data-testid="metric-container"] {{
        background: {card_color};
        padding: 22px;
        border-radius: 18px;
        border: 1px solid rgba(148,163,184,0.25);
        box-shadow: 0 8px 22px rgba(0,0,0,0.08);
    }}

    h1, h2, h3 {{
        color: {text_color};
        font-weight: 950;
    }}

    p, span, label {{
        color: {text_color};
    }}



    /* Roadmap.sh inspired menu and cards */
    .roadmap-shell {{
        background: linear-gradient(180deg, #0B1220 0%, #111827 100%);
        border: 1px solid rgba(148,163,184,0.18);
        border-radius: 26px;
        padding: 34px;
        color: #E5F0FF;
        box-shadow: 0 18px 44px rgba(15,23,42,0.30);
        margin-bottom: 26px;
    }}
    .roadmap-navbar {{
        background: rgba(15,23,42,0.94);
        border: 1px solid rgba(148,163,184,0.22);
        border-radius: 18px;
        padding: 16px 20px;
        display:flex;
        justify-content:space-between;
        align-items:center;
        box-shadow: 0 12px 30px rgba(15,23,42,0.24);
        margin-bottom: 24px;
    }}
    .roadmap-brand {{
        display:flex;
        gap:12px;
        align-items:center;
        color:#F8FAFC !important;
        font-weight:950;
        font-size:28px;
    }}
    .brand-icon {{
        width:42px;
        height:42px;
        display:flex;
        align-items:center;
        justify-content:center;
        border-radius:12px;
        background:#FFFFFF;
        color:#0F172A;
        font-weight:950;
    }}
    .roadmap-menu {{
        display:flex;
        align-items:center;
        gap:12px;
        color:#CBD5E1 !important;
        font-weight:800;
    }}
    .menu-item {{
        position:relative;
        padding:10px 12px;
        border-radius:12px;
        cursor:pointer;
        color:#CBD5E1 !important;
    }}
    .menu-item:hover {{
        background:rgba(148,163,184,0.13);
        color:#FFFFFF !important;
    }}
    .drop-panel {{
        display:none;
        position:absolute;
        top:44px;
        left:0;
        min-width:300px;
        background:#1E293B;
        border:1px solid rgba(148,163,184,0.24);
        border-radius:16px;
        padding:12px;
        z-index:9999;
        box-shadow:0 20px 48px rgba(0,0,0,0.35);
    }}
    .menu-item:hover .drop-panel {{ display:block; }}
    .drop-row {{
        display:flex;
        gap:12px;
        align-items:center;
        padding:12px;
        border-radius:14px;
        color:#E2E8F0 !important;
        transition:all .18s ease;
    }}
    .drop-row:hover {{ background:#334155; transform:translateX(4px); }}
    .drop-icon {{
        width:42px; height:42px; border-radius:50%;
        display:flex; align-items:center; justify-content:center;
        background:#64748B; color:white; font-size:20px;
    }}
    .drop-title {{ font-size:16px; font-weight:950; color:#FFFFFF !important; }}
    .drop-sub {{ font-size:13px; color:#AFC4DD !important; font-weight:650; }}
    .roadmap-hero {{ text-align:center; padding:52px 24px 30px; color:#E5F0FF !important; }}
    .roadmap-title {{
        font-size:58px; font-weight:950; line-height:1.05;
        letter-spacing:-1.5px; color:#F8FAFC !important;
    }}
    .gradient-word {{
        background: linear-gradient(90deg, #60A5FA, #C084FC, #F97316);
        -webkit-background-clip:text;
        -webkit-text-fill-color:transparent;
    }}
    .roadmap-subtitle {{
        max-width:780px; margin:18px auto 0; font-size:19px; line-height:1.7;
        color:#BBD0EA !important;
    }}
    .roadmap-grid {{
        display:grid; grid-template-columns: repeat(3, minmax(0, 1fr));
        gap:14px; margin-top:22px;
    }}
    .roadmap-tile {{
        background:#111827; border:1px solid rgba(148,163,184,0.22);
        color:#BBD0EA !important; border-radius:12px; padding:18px 18px;
        display:flex; justify-content:space-between; align-items:center;
        min-height:60px; transition: all .2s ease;
    }}
    .roadmap-tile:hover {{
        border-color:#60A5FA; transform:translateY(-4px);
        box-shadow: 0 18px 36px rgba(37,99,235,0.18);
        color:#FFFFFF !important;
    }}
    .bookmark {{ opacity:.45; font-size:17px; }}
    .pill-heading {{
        display:inline-flex; align-items:center; gap:8px; background:#111827;
        color:#BBD0EA !important; border:1px solid rgba(148,163,184,0.24);
        border-radius:999px; padding:8px 16px; font-weight:800; margin:12px auto;
    }}
    .profile-setup-card {{
        background: linear-gradient(135deg, rgba(30,41,59,0.96), rgba(15,23,42,0.96));
        color:#F8FAFC !important; border:1px solid rgba(148,163,184,0.22);
        border-radius:24px; padding:26px; box-shadow:0 16px 42px rgba(15,23,42,0.24);
        margin-bottom:24px;
    }}
    .profile-setup-card p {{ color:#BBD0EA !important; }}
    .section-chip {{
        display:inline-block; background:rgba(96,165,250,0.14);
        border:1px solid rgba(96,165,250,0.25); color:#BFDBFE !important;
        padding:7px 13px; border-radius:999px; font-weight:850; margin-bottom:12px;
    }}

    @media (max-width: 900px) {{
        .landing-hero {{ grid-template-columns: 1fr; }}
        .landing-title {{ font-size: 38px; }}
    }}


    /* -------- Modern dashboard rebuild inspired by reference -------- */
    .fresh-navbar {{
        width: 100%;
        background: linear-gradient(90deg, #0284C7, #14B8A6) !important;
        color: white;
        border-radius: 18px !important;
        padding: 18px 28px;
        box-shadow: 0 12px 32px rgba(2,132,199,0.22);
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 18px;
    }}

    .fresh-brand {{
        font-size: 34px !important;
        font-weight: 950 !important;
        color: white !important;
        letter-spacing: -0.8px;
    }}

    .dashboard-hero {{
        background: radial-gradient(circle at 92% 12%, rgba(56,189,248,0.12), transparent 26%),
                    linear-gradient(135deg, #020617 0%, #071426 60%, #0B1220 100%);
        border-radius: 26px;
        padding: 42px;
        margin: 18px 0 26px 0;
        box-shadow: 0 22px 55px rgba(15,23,42,0.26);
        border: 1px solid rgba(148,163,184,0.18);
    }}

    .dashboard-badge {{
        display: inline-block;
        padding: 10px 18px;
        border-radius: 999px;
        background: rgba(59,130,246,0.18);
        color: #F8FAFC !important;
        font-weight: 900;
        border: 1px solid rgba(147,197,253,0.26);
        margin-bottom: 22px;
    }}

    .dashboard-title {{
        font-size: 46px;
        line-height: 1.08;
        color: #F8FAFC !important;
        font-weight: 950;
        margin-bottom: 16px;
        letter-spacing: -1.2px;
    }}

    .dashboard-subtitle {{
        font-size: 19px;
        color: #D8E7F7 !important;
        line-height: 1.65;
        max-width: 760px;
        margin-bottom: 28px;
        font-weight: 650;
    }}

    .readiness-strip {{
        background: linear-gradient(135deg, rgba(255,255,255,0.98), rgba(248,250,252,0.96));
        border-radius: 24px;
        padding: 22px 28px;
        display: grid;
        grid-template-columns: 110px 1fr 120px 120px 140px;
        gap: 22px;
        align-items: center;
        box-shadow: 0 14px 34px rgba(0,0,0,0.18);
    }}

    .readiness-icons {{
        display: flex;
        gap: 16px;
        justify-content: center;
        align-items: center;
        font-size: 58px;
    }}

    .readiness-title {{
        font-size: 30px;
        color: #0F172A !important;
        font-weight: 950;
        margin-bottom: 12px;
    }}

    .readiness-note {{
        color: #64748B !important;
        font-size: 16px;
        font-weight: 700;
        margin-top: 12px;
    }}

    .readiness-score {{
        color: #10B981 !important;
        font-size: 34px;
        font-weight: 950;
        text-align: center;
    }}

    .readiness-level {{
        color: #F59E0B !important;
        font-size: 26px;
        font-weight: 950;
        text-align: center;
    }}

    .readiness-status {{
        color: #10B981 !important;
        font-size: 18px;
        font-weight: 950;
        text-align: center;
        padding: 12px 16px;
        border: 1px solid rgba(16,185,129,0.22);
        border-radius: 999px;
        background: rgba(16,185,129,0.08);
    }}

    .progress-track {{
        width: 100%;
        height: 16px;
        border-radius: 999px;
        background: #E5E7EB;
        overflow: hidden;
    }}

    .progress-fill {{
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #10B981, #14B8A6);
    }}

    .stat-card {{
        padding: 24px !important;
        min-height: 164px !important;
        border-radius: 24px !important;
        border-left: 5px solid {primary} !important;
        background: {card_color} !important;
        position: relative;
        overflow: hidden;
    }}

    .stat-card:after {{
        content: "";
        position: absolute;
        left: 20px;
        right: 20px;
        bottom: 16px;
        height: 32px;
        border-radius: 50%;
        opacity: 0.35;
        background: linear-gradient(90deg, rgba(2,132,199,0.20), rgba(20,184,166,0.20));
    }}

    .stat-icon {{
        display:inline-flex;
        width:64px;
        height:64px;
        border-radius:18px;
        align-items:center;
        justify-content:center;
        font-size:32px;
        background:rgba(14,165,233,0.12);
        margin-bottom:12px;
    }}

    .quick-card {{
        background: {card_color};
        border-radius: 24px;
        padding: 26px;
        min-height: 150px;
        border: 1px solid rgba(148,163,184,0.22);
        box-shadow: 0 12px 30px rgba(15,23,42,0.08);
        transition: all .22s ease;
    }}

    .quick-card:hover {{
        transform: translateY(-6px);
        box-shadow: 0 18px 40px rgba(15,23,42,0.14);
        border-color: {primary};
    }}

    .quick-icon {{
        width:64px;
        height:64px;
        border-radius:18px;
        display:flex;
        align-items:center;
        justify-content:center;
        font-size:34px;
        background:rgba(14,165,233,0.12);
        margin-bottom:14px;
    }}

    .quick-title {{
        font-size:20px;
        font-weight:950;
        color:{text_color} !important;
        margin-bottom:8px;
    }}

    .quick-text {{
        color:{sub_text} !important;
        font-weight:650;
        line-height:1.45;
    }}



    .whitebox-panel {{
        background: {card_color};
        border-radius: 24px;
        padding: 24px;
        margin: 18px 0;
        border: 1px solid rgba(148,163,184,0.24);
        box-shadow: 0 12px 30px rgba(15,23,42,0.10);
    }}
    .whitebox-title {{ font-size: 24px; font-weight: 950; color: {text_color} !important; margin-bottom: 10px; }}
    .whitebox-sub {{ color: {sub_text} !important; font-weight: 650; margin-bottom: 16px; }}
    .formula-box {{ background: linear-gradient(135deg, rgba(14,165,233,0.12), rgba(20,184,166,0.10)); border: 1px solid rgba(14,165,233,0.25); border-radius: 18px; padding: 18px; color: {text_color} !important; font-weight: 750; line-height: 1.7; }}
    .confidence-meter {{ background: #E5E7EB; height: 18px; border-radius: 999px; overflow: hidden; margin: 12px 0; }}
    .confidence-fill {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, #10B981, #14B8A6); }}
    .agent-step {{ background: linear-gradient(135deg, rgba(2,132,199,0.12), rgba(139,92,246,0.10)); border: 1px solid rgba(148,163,184,0.24); border-radius: 18px; padding: 16px; text-align: center; font-weight: 900; color: {text_color} !important; box-shadow: 0 8px 22px rgba(15,23,42,0.08); }}
    .agent-arrow {{ text-align: center; font-size: 22px; font-weight: 950; color: {primary} !important; margin: 4px 0; }}
    .reason-card {{ background: {card_color}; border-left: 7px solid {primary}; border-radius: 20px; padding: 20px; margin: 14px 0; box-shadow: 0 10px 28px rgba(15,23,42,0.10); border-top: 1px solid rgba(148,163,184,0.20); border-right: 1px solid rgba(148,163,184,0.20); border-bottom: 1px solid rgba(148,163,184,0.20); }}
    .reason-card h3 {{ color: {text_color} !important; margin: 0 0 10px 0; font-size: 22px; }}
    .reason-card li {{ color: {text_color} !important; font-weight: 650; margin-bottom: 6px; }}
    .priority-pill {{ display: inline-block; padding: 7px 12px; border-radius: 999px; background: rgba(14,165,233,0.14); color: {primary} !important; font-weight: 900; margin-top: 8px; }}



    /* -------- Colorful career roadmap flowchart -------- */
    .career-map-wrap {{
        background: linear-gradient(180deg, rgba(255,255,255,0.92), rgba(239,248,255,0.96));
        border: 1px solid rgba(14,165,233,0.20);
        border-radius: 26px;
        padding: 30px 26px;
        margin: 18px 0 28px 0;
        box-shadow: 0 18px 45px rgba(15,23,42,0.12);
        overflow-x: auto;
    }}
    .career-map-title {{ text-align:center; font-size: 30px; font-weight: 950; color: #0F172A !important; margin-bottom: 8px; }}
    .career-map-sub {{ text-align:center; color: #475569 !important; font-weight: 700; margin-bottom: 24px; }}
    .career-map-grid {{ display: grid; gap: 14px 18px; align-items: center; min-width: 860px; }}
    .map-main-node {{ background: #FACC15; border: 2px solid #111827; color: #111827 !important; border-radius: 10px; padding: 13px 18px; text-align:center; font-weight: 950; box-shadow: 0 8px 0 rgba(15,23,42,0.12); }}
    .map-side-box {{ background: #FFE6A3; border: 2px solid #111827; border-radius: 10px; padding: 12px; color:#111827 !important; font-weight: 850; min-height: 48px; box-shadow: 0 8px 0 rgba(15,23,42,0.08); transition: transform .18s ease, box-shadow .18s ease; }}
    .map-side-box:hover, .map-main-node:hover {{ transform: translateY(-4px); box-shadow: 0 14px 26px rgba(15,23,42,0.18); }}
    .map-left {{ text-align:right; }}
    .map-right {{ text-align:left; }}
    .map-connector {{ height: 2px; border-top: 3px dotted #2563EB; position: relative; }}
    .map-connector:after {{ content: ""; position: absolute; top: -7px; right: -3px; width: 10px; height: 10px; border-radius: 50%; background: #8B5CF6; border: 2px solid #FFFFFF; }}
    .map-connector.left:after {{ left: -3px; right: auto; }}
    .map-center-line {{ width: 4px; height: 22px; background: #2563EB; border-radius: 10px; margin: 0 auto; }}
    .map-project-card {{ background: #FFFFFF; border: 2px dashed rgba(15,23,42,0.25); border-radius: 16px; padding: 16px; text-align:center; color:#111827 !important; font-weight: 850; box-shadow: 0 10px 24px rgba(15,23,42,0.10); }}
    .legend-row {{ display:flex; justify-content:center; gap:14px; flex-wrap:wrap; margin: 12px 0 24px 0; }}
    .legend-pill {{ background:#FFFFFF; border:1px solid rgba(148,163,184,0.35); border-radius:999px; padding:8px 12px; color:#0F172A !important; font-weight:800; box-shadow:0 6px 14px rgba(15,23,42,0.08); }}

    @media (max-width: 1000px) {{
        .readiness-strip {{ grid-template-columns: 1fr; text-align:center; }}
        .dashboard-title {{ font-size: 36px; }}
    }}

        div[data-baseweb="select"] * {{
        color: #111827 !important;
        font-size: 15px !important;
        font-weight: 800 !important;
    }}

    div[data-baseweb="popover"] * {{
        color: #111827 !important;
        font-size: 15px !important;
        font-weight: 800 !important;
    }}

    div[data-baseweb="menu"] li {{
        color: #111827 !important;
        font-weight: 800 !important;
    }}

    div[data-baseweb="menu"] li:hover {{
        background: #E0F2FE !important;
        color: #000000 !important;
    }}

    </style>
    """,
    unsafe_allow_html=True
)


def render_top_bar(active_page="Home"):

    # Home page: simple navbar with only brand + Home + Dark mode
    if active_page == "Home":

        nav_col, right_col = st.columns([8, 2])

        with nav_col:
            st.markdown(
                """
                <div class="fresh-navbar">
                    <div class="fresh-brand">🎓 EduXAgent</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with right_col:
            st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)

            home_col, theme_col = st.columns([1, 1])

            with home_col:
                if st.button(
                    "🏠 Home",
                    use_container_width=True,
                    key="home_btn_top_home"
                ):
                    st.session_state.page = "home"
                    st.rerun()

            with theme_col:
                st.toggle(
                    "🌙 Dark",
                    key="dark_mode"
                )

        return

    # Inside pages: clickable navigation buttons
    nav_col, right_col = st.columns([8, 2])

    with nav_col:

        st.markdown(
            """
            <div class="fresh-navbar" style="margin-bottom:10px;">
                <div class="fresh-brand">🎓 EduXAgent</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with right_col:

        st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)

        home_col, theme_col = st.columns([1, 1])

        with home_col:

            if st.button(
                "🏠 Home",
                use_container_width=True,
                key=f"home_btn_right_{active_page}"
            ):

                st.session_state.page = "home"
                st.rerun()

        with theme_col:

            st.toggle(
                "🌙 Dark",
                key="dark_mode"
            )

    if st.session_state.get("show_ai_mentor", False):
        with st.expander("🤖 EduXAgent AI Mentor", expanded=True):
            mentor_question = st.text_input(
                "Ask anything about your learning path, skills, courses, or projects:",
                key="mentor_question"
            )
            if st.button("Ask Mentor", key="ask_mentor_btn"):
                if mentor_question.strip():
                    st.success(ask_ai_mentor(mentor_question))
                else:
                    st.warning("Please type a question first.")


def render_home_content():

    st.markdown(
        """
        <div class="roadmap-shell">
            <div class="roadmap-hero">
                <div class="hero-badge">✦ AI-Powered White-Box Learning Platform</div>
                <div class="roadmap-title">Build Your Career with <span class="gradient-word">Transparent AI</span></div>
                <div class="roadmap-subtitle">
                    EduXAgent recommends courses, explains every decision, maps your skill gaps,
                    and turns your career goal into a clear roadmap with projects and analytics.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="section-title">🚀 Platform Highlights</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class='feature-card'>
                <h3>🧠 White-Box AI</h3>
                <p>Every course recommendation includes reasons, factors, and decision traces.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class='feature-card'>
                <h3>🎯 Career Guidance</h3>
                <p>Select a career goal and discover the exact skills needed to improve.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class='feature-card'>
                <h3>📊 Skill Analytics</h3>
                <p>Track strengths, weaknesses, match score, readiness score, and progress.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-title">📚 Learning Modules</div>', unsafe_allow_html=True)

    m1, m2, m3, m4, m5, m6 = st.columns(6)
    modules = [
        (m1, "🧮", "Aptitude"),
        (m2, "💬", "Communication"),
        (m3, "💻", "Programming"),
        (m4, "🧩", "Projects"),
        (m5, "📈", "Analytics"),
        (m6, "🎤", "Interview")
    ]

    for col, icon, title in modules:
        with col:
            st.markdown(
                f"""
                <div class='module-card'>
                    <div class='module-icon'>{icon}</div>
                    <b>{title}</b>
                </div>
                """,
                unsafe_allow_html=True
            )


# --------------------------------
# Visual Career Roadmap Helpers
# --------------------------------

def get_visual_career_roadmap(career_goal):
    'Return roadmap nodes for a colorful roadmap-style flowchart.'
    goal = str(career_goal).lower()
    roadmaps = {
        "frontend": {"title": "Frontend Developer Roadmap", "main": ["Internet Basics", "HTML & Semantic Structure", "CSS Layouts", "JavaScript", "React", "API Integration", "Portfolio Project"], "left": ["How websites work", "Forms & tables", "Flexbox / Grid", "DOM & Events", "Components", "Git & GitHub", "Deploy on Netlify"], "right": ["HTTP / DNS", "Accessibility", "Responsive Design", "Fetch API", "State & Hooks", "Testing Basics", "Resume Project"]},
        "full stack": {"title": "Full Stack Developer Roadmap", "main": ["Frontend Basics", "JavaScript", "Backend Language", "Databases", "REST APIs", "Authentication", "Full Stack Project"], "left": ["HTML / CSS", "React", "Python / Node.js", "SQL / MongoDB", "Postman", "JWT / Sessions", "GitHub"], "right": ["Responsive UI", "State Management", "Flask / Express", "ORM Basics", "CRUD", "Security", "Deploy App"]},
        "backend": {"title": "Backend Developer Roadmap", "main": ["Internet & Server Basics", "Pick Backend Language", "Databases", "Learn APIs", "Authentication", "Caching & Queues", "Backend Project"], "left": ["HTTP / DNS", "Python / Java / Node", "MySQL / PostgreSQL", "REST / JSON", "JWT / OAuth", "Redis", "GitHub"], "right": ["Hosting", "Frameworks", "Schema Design", "Postman", "Security", "Logs", "Deploy API"]},
        "data scientist": {"title": "Data Scientist Roadmap", "main": ["Python", "Statistics", "Data Cleaning", "Visualization", "Machine Learning", "Model Evaluation", "Data Science Project"], "left": ["NumPy", "Probability", "Pandas", "Matplotlib", "Regression", "Accuracy / F1", "Kaggle Dataset"], "right": ["Pandas", "Hypothesis", "EDA", "Plotly", "Classification", "Explainability", "Deploy Dashboard"]},
        "data analyst": {"title": "Data Analyst Roadmap", "main": ["Excel", "SQL", "Statistics", "Data Cleaning", "Power BI", "Business Insights", "Analytics Dashboard"], "left": ["Formulas", "SELECT / JOIN", "Mean / SD", "Missing Values", "Charts", "KPIs", "Report"], "right": ["Pivot Tables", "GROUP BY", "Correlation", "Validation", "DAX Basics", "Storytelling", "Presentation"]},
        "ml engineer": {"title": "ML Engineer Roadmap", "main": ["Python", "Machine Learning", "Deep Learning", "MLOps", "APIs", "Deployment", "ML System Project"], "left": ["Pandas", "Scikit-learn", "Neural Nets", "Docker", "FastAPI", "Cloud", "Monitoring"], "right": ["Statistics", "Evaluation", "TensorFlow", "Pipelines", "Model Serving", "CI/CD", "Explainability"]},
        "ai researcher": {"title": "AI Researcher Roadmap", "main": ["Mathematics", "Python", "ML Foundations", "Deep Learning", "Paper Reading", "Experiments", "Research Prototype"], "left": ["Linear Algebra", "NumPy", "Algorithms", "CNN / RNN", "IEEE / ACM", "Metrics", "Ablation Study"], "right": ["Probability", "Pandas", "Optimization", "Transformers", "Literature Review", "Results", "Paper Draft"]},
        "data engineer": {"title": "Data Engineer Roadmap", "main": ["Python", "SQL", "Data Modeling", "Big Data", "Cloud", "ETL Pipelines", "Data Engineering Project"], "left": ["Scripting", "Joins", "Warehousing", "Spark", "AWS/Azure", "Airflow", "Batch Pipeline"], "right": ["Pandas", "Indexes", "Schemas", "Hadoop", "Storage", "Validation", "Dashboard Feed"]},
        "ui/ux": {"title": "UI/UX Designer Roadmap", "main": ["Design Basics", "UX Research", "Wireframing", "Figma", "Prototyping", "Usability Testing", "Portfolio Case Study"], "left": ["Color / Typography", "Personas", "Low-fi", "Components", "Clickable Flow", "Feedback", "Before/After"], "right": ["Spacing", "Journey Map", "User Flow", "Auto Layout", "Interactions", "Iteration", "Design System"]},
        "cyber": {"title": "Cyber Security Roadmap", "main": ["Networking", "Linux", "Security Basics", "Web Security", "Tools", "Risk Reporting", "Security Project"], "left": ["TCP/IP", "Commands", "CIA Triad", "OWASP", "Wireshark", "Controls", "Checklist"], "right": ["DNS/HTTP", "Permissions", "Auth", "Vulnerabilities", "Nmap", "Evidence", "Awareness Module"]},
        "cloud": {"title": "Cloud Engineer Roadmap", "main": ["Linux", "Networking", "Cloud Basics", "Compute & Storage", "Docker", "Monitoring", "Cloud Deployment Project"], "left": ["CLI", "DNS", "AWS/Azure", "VMs", "Containers", "Logs", "Architecture"], "right": ["Shell", "Security Groups", "IAM", "Databases", "CI/CD", "Cost", "Documentation"]},
        "devops": {"title": "DevOps Engineer Roadmap", "main": ["Linux", "Git & GitHub", "Docker", "Kubernetes", "CI/CD", "Monitoring", "DevOps Project"], "left": ["Shell", "Branches", "Images", "Pods", "GitHub Actions", "Logs", "Pipeline"], "right": ["Permissions", "Pull Requests", "Compose", "Services", "Testing", "Alerts", "Deployment"]},
        "mobile": {"title": "Mobile App Developer Roadmap", "main": ["Programming", "UI Layouts", "App Navigation", "Local Storage", "Firebase/API", "Testing", "Mobile App Project"], "left": ["Java/Kotlin", "Widgets", "Screens", "SQLite", "Auth", "Emulator", "APK"], "right": ["Flutter", "Forms", "State", "Preferences", "Cloud Data", "Debugging", "Play Store Prep"]},
        "blockchain": {"title": "Blockchain Developer Roadmap", "main": ["Blockchain Basics", "Solidity", "Smart Contracts", "Web3", "Wallet Integration", "Testing", "DApp Project"], "left": ["Hashing", "Functions", "Events", "Frontend", "MetaMask", "Remix", "Deploy"], "right": ["Consensus", "Mappings", "Security", "ethers.js", "Transactions", "Audit", "Demo"]},
        "product manager": {"title": "AI Product Manager Roadmap", "main": ["AI Basics", "User Research", "Requirements", "Product Roadmap", "Metrics", "Communication", "Product Case Study"], "left": ["ML Concepts", "Personas", "User Stories", "Priorities", "KPIs", "Presentation", "PRD"], "right": ["Ethics", "Pain Points", "Features", "MVP", "A/B Thinking", "Stakeholders", "Launch Plan"]},
        "software tester": {"title": "Software Tester Roadmap", "main": ["Testing Basics", "Test Cases", "Manual Testing", "Automation", "Selenium", "Bug Reports", "QA Project"], "left": ["SDLC", "Scenarios", "Forms", "Scripts", "Locators", "Severity", "Test Plan"], "right": ["STLC", "Expected Output", "Regression", "Framework", "Reports", "Evidence", "Automation Demo"]},
        "software developer": {"title": "Software Developer Roadmap", "main": ["Programming", "OOP", "DSA", "DBMS", "Git", "System Design Basics", "Software Project"], "left": ["Logic", "Classes", "Arrays", "SQL", "Commits", "Architecture", "CRUD App"], "right": ["Debugging", "Inheritance", "Sorting", "ER Diagram", "Branches", "APIs", "Documentation"]},
        "network": {"title": "Network Engineer Roadmap", "main": ["Networking Basics", "Routing", "Switching", "Linux", "Security", "Troubleshooting", "Network Project"], "left": ["OSI", "Static Routes", "VLANs", "Commands", "Firewall", "ping/tracert", "Diagram"], "right": ["TCP/IP", "Protocols", "Subnetting", "Servers", "VPN", "Logs", "Report"]}
    }
    for key, value in roadmaps.items():
        if key in goal:
            return value
    return {"title": f"{career_goal} Roadmap", "main": ["Foundation", "Core Skills", "Tools", "Practice", "Project", "Deployment", "Portfolio"], "left": ["Basics", "Concepts", "Software", "Exercises", "Mini Project", "Testing", "Resume"], "right": ["Terminology", "Use Cases", "Workflow", "Examples", "Documentation", "Feedback", "Presentation"]}


def render_visual_career_roadmap(career_goal):
    """Render a colorful roadmap flowchart inside a Streamlit component so raw HTML is never displayed."""
    data = get_visual_career_roadmap(career_goal)

    rows = []
    for i, topic in enumerate(data["main"]):
        rows.append(
            f"""
            <div class="map-side-box map-left">{_safe_html(data["left"][i])}</div>
            <div class="map-connector left"></div>
            <div class="map-main-node">{_safe_html(topic)}</div>
            <div class="map-connector"></div>
            <div class="map-side-box map-right">{_safe_html(data["right"][i])}</div>
            """
        )

        if i != len(data["main"]) - 1:
            rows.append(
                """
                <div></div><div></div>
                <div class="map-center-line"></div>
                <div></div><div></div>
                """
            )

    rows_html = ''.join(rows)
    component_height = 260 + (len(data["main"]) * 88)

    html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
    * {{
        box-sizing: border-box;
        font-family: Arial, Helvetica, sans-serif;
    }}

    body {{
        margin: 0;
        background: transparent;
    }}

    .career-map-wrap {{
        background: linear-gradient(180deg, rgba(255,255,255,0.96), rgba(239,248,255,0.98));
        border: 1px solid rgba(14,165,233,0.22);
        border-radius: 26px;
        padding: 30px 26px;
        margin: 0;
        box-shadow: 0 18px 45px rgba(15,23,42,0.12);
        overflow-x: auto;
    }}

    .career-map-title {{
        text-align: center;
        font-size: 30px;
        font-weight: 950;
        color: #0F172A;
        margin-bottom: 8px;
    }}

    .career-map-sub {{
        text-align: center;
        color: #475569;
        font-weight: 700;
        margin-bottom: 22px;
    }}

    .legend-row {{
        display: flex;
        justify-content: center;
        gap: 14px;
        flex-wrap: wrap;
        margin: 12px 0 24px 0;
    }}

    .legend-pill {{
        background: #FFFFFF;
        border: 1px solid rgba(148,163,184,0.35);
        border-radius: 999px;
        padding: 8px 12px;
        color: #0F172A;
        font-weight: 800;
        box-shadow: 0 6px 14px rgba(15,23,42,0.08);
    }}

    .career-map-grid {{
        display: grid;
        grid-template-columns: 1fr 70px 1.1fr 70px 1fr;
        gap: 14px 18px;
        align-items: center;
        min-width: 860px;
    }}

    .map-main-node {{
        background: #FACC15;
        border: 2px solid #111827;
        color: #111827;
        border-radius: 10px;
        padding: 13px 18px;
        text-align: center;
        font-weight: 950;
        box-shadow: 0 8px 0 rgba(15,23,42,0.12);
        transition: transform .18s ease, box-shadow .18s ease;
    }}

    .map-side-box {{
        background: #FFE6A3;
        border: 2px solid #111827;
        border-radius: 10px;
        padding: 12px;
        color: #111827;
        font-weight: 850;
        min-height: 48px;
        box-shadow: 0 8px 0 rgba(15,23,42,0.08);
        transition: transform .18s ease, box-shadow .18s ease;
    }}

    .map-side-box:hover,
    .map-main-node:hover {{
        transform: translateY(-4px);
        box-shadow: 0 14px 26px rgba(15,23,42,0.18);
    }}

    .map-left {{
        text-align: right;
    }}

    .map-right {{
        text-align: left;
    }}

    .map-connector {{
        height: 2px;
        border-top: 3px dotted #2563EB;
        position: relative;
    }}

    .map-connector:after {{
        content: "";
        position: absolute;
        top: -7px;
        right: -3px;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: #8B5CF6;
        border: 2px solid #FFFFFF;
    }}

    .map-connector.left:after {{
        left: -3px;
        right: auto;
    }}

    .map-center-line {{
        width: 4px;
        height: 22px;
        background: #2563EB;
        border-radius: 10px;
        margin: 0 auto;
    }}

    .map-project-card {{
        background: #FFFFFF;
        border: 2px dashed rgba(15,23,42,0.25);
        border-radius: 16px;
        padding: 16px;
        text-align: center;
        color: #111827;
        font-weight: 850;
        box-shadow: 0 10px 24px rgba(15,23,42,0.10);
    }}
</style>
</head>

<body>
    <div class="career-map-wrap">
        <div class="career-map-title">🗺️ {_safe_html(data["title"])}</div>
        <div class="career-map-sub">A colorful roadmap-style flowchart generated for your selected career path.</div>

        <div class="legend-row">
            <span class="legend-pill">🟡 Core Path</span>
            <span class="legend-pill">🟣 Recommended Skills</span>
            <span class="legend-pill">🔵 Learning Order</span>
            <span class="legend-pill">✅ Project Outcome</span>
        </div>

        <div class="career-map-grid">
            {rows_html}
        </div>

        <div style="height:18px"></div>
        <div class="map-project-card">🎯 Final Outcome: Build and document a portfolio project for {_safe_html(str(career_goal))}</div>
    </div>
</body>
</html>
"""
    components.html(html, height=component_height, scrolling=True)

def pdf_wrapped_text(pdf, text, x, y, max_width, line_height=14, font_name="Helvetica", font_size=10):
    pdf.setFont(font_name, font_size)

    words = str(text).split()
    line = ""

    for word in words:
        test_line = line + " " + word if line else word

        if pdf.stringWidth(test_line, font_name, font_size) <= max_width:
            line = test_line
        else:
            pdf.drawString(x, y, line)
            y -= line_height
            line = word

    if line:
        pdf.drawString(x, y, line)
        y -= line_height

    return y


def add_pdf_header(pdf, title, width, height):
    pdf.setFillColor(colors.HexColor("#0F172A"))
    pdf.rect(0, height - 82, width, 82, fill=1, stroke=0)

    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(45, height - 38, title)

    pdf.setFont("Helvetica", 9)
    pdf.drawString(45, height - 58, "Generated by EduXAgent | Explainable Agentic AI Learning System")


def create_pdf_report(
    career_goal,
    learning_level,
    match_score,
    skill_scores,
    learning_path,
    roadmap,
    recommended_projects,
    explanation
):

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    pdf.setTitle("EduXAgent Personalized Learning Report")

    width, height = A4
    left = 45
    right = 45
    max_width = width - left - right

    add_pdf_header(pdf, "EduXAgent Personalized Learning Report", width, height)

    y = height - 115

    # Summary Card
    pdf.setFillColor(colors.HexColor("#EEF8FF"))
    pdf.setStrokeColor(colors.HexColor("#0284C7"))
    pdf.roundRect(left, y - 80, max_width, 72, 12, fill=1, stroke=1)

    pdf.setFillColor(colors.HexColor("#0F172A"))
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(left + 18, y - 28, f"Career Goal: {career_goal}")
    pdf.drawString(left + 18, y - 48, f"Learning Level: {learning_level}")
    pdf.drawString(left + 18, y - 68, f"Career Match Score: {match_score}%")

    y -= 115

    def section_title(title, y_pos):
        pdf.setFillColor(colors.HexColor("#0F172A"))
        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(left, y_pos, title)
        return y_pos - 24

    def check_space(y_pos, needed=80):
        if y_pos < needed:
            pdf.showPage()
            add_pdf_header(pdf, "EduXAgent Personalized Learning Report", width, height)
            return height - 115
        return y_pos

    # Skill Scores
    y = section_title("Skill Scores", y)
    pdf.setFont("Helvetica", 10)

    for skill, score in skill_scores.items():
        y = check_space(y)
        pdf.setFillColor(colors.HexColor("#FFFFFF"))
        pdf.setStrokeColor(colors.HexColor("#CBD5E1"))
        pdf.roundRect(left, y - 18, max_width, 24, 6, fill=1, stroke=1)

        pdf.setFillColor(colors.HexColor("#0F172A"))
        pdf.setFont("Helvetica-Bold", 10)
        pdf.drawString(left + 12, y - 10, f"{skill}")

        pdf.setFont("Helvetica", 10)
        pdf.drawRightString(width - right - 12, y - 10, f"{score}/100")

        y -= 32

    y -= 10

    # Recommended Courses
    y = check_space(y, 120)
    y = section_title("Recommended Courses", y)

    for course in learning_path["recommended_courses"]:
        y = check_space(y)

        pdf.setFillColor(colors.HexColor("#F0F9FF"))
        pdf.setStrokeColor(colors.HexColor("#38BDF8"))
        pdf.roundRect(left, y - 20, max_width, 26, 7, fill=1, stroke=1)

        pdf.setFillColor(colors.HexColor("#0F172A"))
        pdf.setFont("Helvetica-Bold", 10)
        pdf.drawString(left + 12, y - 11, f"- {course}")

        y -= 34

# ============================================================
# STEPS TO LEARN EACH RECOMMENDED COURSE
# ============================================================

    pdf.showPage()
    add_pdf_header(
        pdf,
        "Personalized Steps to Learn",
        width,
        height
    )

    y = height - 115

    pdf.setFillColor(colors.HexColor("#475569"))
    pdf.setFont("Helvetica", 10)
    pdf.drawString(
        left,
        y,
        f"Personalized learning steps for your {career_goal} career path"
    )

    y -= 35

    for course in learning_path["recommended_courses"]:

        y = check_space(y, 170)

        # Course title
        pdf.setFillColor(colors.HexColor("#0F172A"))
        pdf.setFont("Helvetica-Bold", 14)
        pdf.drawString(left, y, f"Course: {course}")

        y -= 25

        # Get personalized steps for this course
        course_steps = generate_course_steps(
            course,
            career_goal
        )

        for step_number, step in enumerate(course_steps, start=1):

            y = check_space(y, 65)

            # Step card
            pdf.setFillColor(colors.HexColor("#F0FDFA"))
            pdf.setStrokeColor(colors.HexColor("#14B8A6"))

            pdf.roundRect(
                left,
                y - 40,
                max_width,
                48,
                8,
                fill=1,
                stroke=1
            )

            # Step number
            pdf.setFillColor(colors.HexColor("#0F766E"))
            pdf.setFont("Helvetica-Bold", 10)

            pdf.drawString(
                left + 14,
                y - 10,
                f"Step {step_number}"
            )

            # Step description
            pdf.setFillColor(colors.HexColor("#0F172A"))

            pdf_wrapped_text(
                pdf,
                step,
                left + 75,
                y - 10,
                max_width - 95,
                line_height=12,
                font_name="Helvetica",
                font_size=9
            )

            y -= 58

        y -= 22

    # Color roadmap on separate clean page
    draw_pdf_career_roadmap(pdf, career_goal, width, height)

    pdf.save()
    buffer.seek(0)
    return buffer


def draw_pdf_career_roadmap(pdf, career_goal, page_width, page_height):
    data = get_visual_career_roadmap(career_goal)

    pdf.showPage()

    left = 32
    right = 32
    top = page_height - 40

    pdf.setFillColor(colors.HexColor("#0F172A"))
    pdf.rect(0, page_height - 86, page_width, 86, fill=1, stroke=0)

    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawCentredString(page_width / 2, page_height - 36, data["title"])

    pdf.setFont("Helvetica", 9)
    pdf.drawCentredString(
        page_width / 2,
        page_height - 58,
        "Colorful roadmap-style flowchart generated by EduXAgent"
    )

    center_x = page_width / 2
    y = page_height - 125

    box_w = 150
    side_w = 128
    box_h = 30
    gap = 32

    for i, main in enumerate(data["main"]):
        if y < 110:
            pdf.showPage()
            pdf.setFillColor(colors.HexColor("#0F172A"))
            pdf.rect(0, page_height - 70, page_width, 70, fill=1, stroke=0)
            pdf.setFillColor(colors.white)
            pdf.setFont("Helvetica-Bold", 16)
            pdf.drawCentredString(page_width / 2, page_height - 40, data["title"] + " Continued")
            y = page_height - 105

        left_text = str(data["left"][i])[:24]
        right_text = str(data["right"][i])[:24]
        main_text = str(main)[:26]

        # Left box
        pdf.setFillColor(colors.HexColor("#FFE6A3"))
        pdf.setStrokeColor(colors.HexColor("#111827"))
        pdf.roundRect(
            center_x - box_w / 2 - gap - side_w,
            y,
            side_w,
            box_h,
            6,
            fill=1,
            stroke=1
        )

        pdf.setFillColor(colors.HexColor("#111827"))
        pdf.setFont("Helvetica-Bold", 7)
        pdf.drawCentredString(
            center_x - box_w / 2 - gap - side_w / 2,
            y + 11,
            left_text
        )

        # Main box
        pdf.setFillColor(colors.HexColor("#FACC15"))
        pdf.setStrokeColor(colors.HexColor("#111827"))
        pdf.roundRect(
            center_x - box_w / 2,
            y,
            box_w,
            box_h,
            6,
            fill=1,
            stroke=1
        )

        pdf.setFillColor(colors.HexColor("#111827"))
        pdf.setFont("Helvetica-Bold", 8)
        pdf.drawCentredString(center_x, y + 11, main_text)

        # Right box
        pdf.setFillColor(colors.HexColor("#FFE6A3"))
        pdf.setStrokeColor(colors.HexColor("#111827"))
        pdf.roundRect(
            center_x + box_w / 2 + gap,
            y,
            side_w,
            box_h,
            6,
            fill=1,
            stroke=1
        )

        pdf.setFillColor(colors.HexColor("#111827"))
        pdf.setFont("Helvetica-Bold", 7)
        pdf.drawCentredString(
            center_x + box_w / 2 + gap + side_w / 2,
            y + 11,
            right_text
        )

        # Connectors
        pdf.setStrokeColor(colors.HexColor("#2563EB"))
        pdf.setLineWidth(1.4)
        pdf.line(
            center_x - box_w / 2 - gap,
            y + box_h / 2,
            center_x - box_w / 2,
            y + box_h / 2
        )
        pdf.line(
            center_x + box_w / 2,
            y + box_h / 2,
            center_x + box_w / 2 + gap,
            y + box_h / 2
        )

        if i != len(data["main"]) - 1:
            pdf.line(center_x, y, center_x, y - 20)

        y -= 48

    pdf.setFillColor(colors.HexColor("#ECFDF5"))
    pdf.setStrokeColor(colors.HexColor("#14B8A6"))
    pdf.roundRect(left, 50, page_width - left - right, 42, 10, fill=1, stroke=1)

    pdf.setFillColor(colors.HexColor("#0F172A"))
    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawCentredString(
        page_width / 2,
        67,
        f"Final Outcome: Build and document a portfolio project for {career_goal}"
    )


# --------------------------------
# White-Box Explainability Helpers
# --------------------------------

def _safe_html(value):
    return str(value).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def get_matched_required_skills(skill_scores, required_skills, threshold=70):
    matched = []
    missing = []
    score_lookup = {str(skill).lower(): score for skill, score in skill_scores.items()}
    for skill in required_skills:
        score = score_lookup.get(str(skill).lower(), None)
        if score is not None and score >= threshold:
            matched.append(skill)
        else:
            missing.append(skill)
    return matched, missing


def calculate_confidence_score(cgpa, match_score, skill_scores, required_skills):
    skill_average = sum(skill_scores.values()) / len(skill_scores) if len(skill_scores) > 0 else 0
    matched, missing = get_matched_required_skills(skill_scores, required_skills)
    cgpa_component = min(100, cgpa * 10)
    coverage_component = (len(matched) / len(required_skills)) * 100 if len(required_skills) > 0 else 60
    confidence = int((cgpa_component * 0.25) + (match_score * 0.35) + (skill_average * 0.25) + (coverage_component * 0.15))
    confidence = max(0, min(100, confidence))
    reasons = [
        f'CGPA contribution: {cgpa_component:.0f}/100',
        f'Career match contribution: {match_score:.0f}/100',
        f'Skill average contribution: {skill_average:.0f}/100',
        f'Required skill coverage: {len(matched)}/{len(required_skills)} skills matched'
    ]
    return confidence, reasons, matched, missing


def find_related_skill(course, skill_scores):
    course_text = str(course).lower()
    for skill in skill_scores:
        if str(skill).lower() in course_text:
            return skill
    if skill_scores:
        return min(skill_scores, key=skill_scores.get)
    return 'General Skill'


def get_course_reason(course, skill_scores, career_goal, required_skills):
    related_skill = find_related_skill(course, skill_scores)
    score = skill_scores.get(related_skill, 0)
    required = related_skill in required_skills
    gap = max(0, 70 - score)
    if score < 40:
        priority = 'High Priority'
    elif score < 70:
        priority = 'Moderate Priority'
    else:
        priority = 'Career Enhancement'
    return {'course': course, 'related_skill': related_skill, 'score': score, 'gap': gap, 'required': required, 'priority': priority, 'career_goal': career_goal}


def render_match_formula(match_score, skill_scores, required_skills):
    matched, missing = get_matched_required_skills(skill_scores, required_skills)
    total_required = len(required_skills)
    matched_count = len(matched)
    formula_result = int((matched_count / total_required) * 100) if total_required > 0 else match_score
    st.markdown(f'''
        <div class="whitebox-panel">
            <div class="whitebox-title">🧮 Explainable Career Match Formula</div>
            <div class="whitebox-sub">This shows how the system explains the career matching decision instead of hiding it like a black box.</div>
            <div class="formula-box">
                Matched Required Skills = {matched_count}<br>
                Total Required Skills = {total_required}<br><br>
                Match Score = (Matched Required Skills / Total Required Skills) × 100<br>
                Match Score = ({matched_count} / {total_required if total_required > 0 else 1}) × 100<br>
                Transparent Formula Score = {formula_result}%<br>
                System Career Match Score = {match_score}%
            </div>
        </div>
    ''', unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        st.success('Matched Skills: ' + (', '.join(matched) if matched else 'No required skills crossed threshold yet'))
    with col_b:
        st.warning('Missing/Weak Skills: ' + (', '.join(missing) if missing else 'No major required skill gap'))


def render_confidence_explanation(cgpa, match_score, skill_scores, required_skills):
    confidence, reasons, matched, missing = calculate_confidence_score(cgpa, match_score, skill_scores, required_skills)
    st.markdown(f'''
        <div class="whitebox-panel">
            <div class="whitebox-title">🔐 Recommendation Confidence Score</div>
            <div class="whitebox-sub">Confidence explains how reliable the recommendation is based on CGPA, skill average, career match, and required skill coverage.</div>
            <div class="formula-box">
                Confidence Formula = CGPA(25%) + Career Match(35%) + Skill Average(25%) + Skill Coverage(15%)
                <div class="confidence-meter"><div class="confidence-fill" style="width:{confidence}%;"></div></div>
                <b>Confidence Score: {confidence}%</b>
            </div>
        </div>
    ''', unsafe_allow_html=True)
    for reason in reasons:
        st.write(f'✅ {reason}')
    if confidence >= 80:
        st.success('High confidence: the recommendation strongly matches the student profile.')
    elif confidence >= 60:
        st.warning('Moderate confidence: useful recommendation, but some skill gaps need improvement.')
    else:
        st.error('Low confidence: more learner data or skill improvement is required.')


def render_agent_workflow():
    steps = ['Student Input', 'LearnerAgent', 'SkillGapAgent', 'CareerAgent', 'LearningPathAgent', 'RoadmapAgent', 'ProjectAgent', 'ExplanationAgent', 'Final Recommendation']
    st.markdown('''
        <div class="whitebox-panel">
            <div class="whitebox-title">🤖 Agentic AI Decision Flow</div>
            <div class="whitebox-sub">This proves EduXAgent is not a single black-box recommender. Each agent performs one transparent role.</div>
        </div>
    ''', unsafe_allow_html=True)
    cols = st.columns(3)
    for index, step in enumerate(steps):
        with cols[index % 3]:
            st.markdown(f'<div class="agent-step">{_safe_html(step)}</div>', unsafe_allow_html=True)
            if index < len(steps) - 1:
                st.markdown('<div class="agent-arrow">↓</div>', unsafe_allow_html=True)


def render_course_reason_card(course, skill_scores, career_goal, required_skills):
    reason = get_course_reason(course, skill_scores, career_goal, required_skills)
    required_text = 'Yes' if reason['required'] else 'Indirectly supports career goal'
    st.markdown(f'''
        <div class="reason-card">
            <h3>📘 {_safe_html(reason['course'])}</h3>
            <ul>
                <li><b>Related Skill:</b> {_safe_html(reason['related_skill'])}</li>
                <li><b>Current Score:</b> {reason['score']}/100</li>
                <li><b>Detected Gap:</b> {reason['gap']} points below target threshold</li>
                <li><b>Required for Career Goal:</b> {required_text}</li>
                <li><b>Career Goal:</b> {_safe_html(reason['career_goal'])}</li>
            </ul>
            <span class="priority-pill">{_safe_html(reason['priority'])}</span>
        </div>
    ''', unsafe_allow_html=True)


def render_clickable_course_selector(courses):
    """Show all recommended courses as clickable buttons and return selected course."""
    if not courses:
        return None

    if "selected_learning_course" not in st.session_state or st.session_state.selected_learning_course not in courses:
        st.session_state.selected_learning_course = courses[0]

    columns = st.columns(3)

    for index, course in enumerate(courses):
        with columns[index % 3]:
            is_selected = st.session_state.selected_learning_course == course
            label = f"✅ {course}" if is_selected else f"📘 {course}"

            if st.button(
                label,
                use_container_width=True,
                key=f"course_select_btn_{index}_{course}"
            ):
                st.session_state.selected_learning_course = course
                st.rerun()

    return st.session_state.selected_learning_course


def generate_course_steps(course, career_goal):
    """Generate specific learning steps for any recommended course/career topic."""
    course_name = str(course).strip()
    course_lower = course_name.lower()
    career_name = str(career_goal).strip()

    course_step_map = {
        "python": [
            "Learn Python syntax, variables, loops, functions, and file handling.",
            "Practice Python programs using lists, dictionaries, tuples, and modules.",
            "Use libraries like NumPy and Pandas for real data handling.",
            "Build a mini project such as student marks analysis or expense tracker.",
            "Document the project on GitHub and explain how Python supports your career goal."
        ],
        "statistics": [
            "Learn mean, median, mode, variance, standard deviation, and probability basics.",
            "Understand distributions, correlation, hypothesis testing, and confidence intervals.",
            "Practice statistics problems using Python or Excel.",
            "Apply statistics on a real dataset and interpret the results.",
            "Create a short report explaining how statistical reasoning supports decisions."
        ],
        "machine learning": [
            "Learn supervised, unsupervised, and reinforcement learning concepts.",
            "Understand data preprocessing, train-test split, model training, and evaluation.",
            "Practice algorithms like Linear Regression, Decision Tree, Random Forest, and KNN.",
            "Build a mini ML project using Scikit-learn.",
            "Evaluate the model and explain predictions using white-box reasoning."
        ],
        "deep learning": [
            "Learn neural networks, activation functions, loss functions, and backpropagation.",
            "Practice TensorFlow or PyTorch basics.",
            "Understand CNNs, RNNs, and transfer learning at a beginner level.",
            "Build a small image/text classification project.",
            "Explain model limitations and when deep learning should be used."
        ],
        "mlops": [
            "Learn Git, GitHub, virtual environments, and project structure.",
            "Understand Docker, APIs, model saving, and deployment basics.",
            "Create an ML pipeline for preprocessing, training, and prediction.",
            "Deploy a model using Streamlit or FastAPI.",
            "Add monitoring, versioning, and documentation for the deployed model."
        ],
        "data visualization": [
            "Learn chart types and when to use bar, line, pie, scatter, and heatmap charts.",
            "Practice Matplotlib, Plotly, or Power BI dashboards.",
            "Clean and prepare data before visualization.",
            "Build an interactive dashboard from a real dataset.",
            "Explain insights clearly using charts and short conclusions."
        ],
        "excel": [
            "Learn formulas, formatting, sorting, filtering, and data validation.",
            "Practice Pivot Tables, charts, VLOOKUP/XLOOKUP, and conditional formatting.",
            "Clean a messy dataset using Excel tools.",
            "Build a small dashboard for sales/student/performance data.",
            "Summarize insights and export the final dashboard for presentation."
        ],
        "sql": [
            "Learn database basics, tables, primary keys, and foreign keys.",
            "Practice SELECT, WHERE, ORDER BY, GROUP BY, and JOIN queries.",
            "Learn aggregate functions, subqueries, views, and constraints.",
            "Create a small database project with 4–5 connected tables.",
            "Write explanation notes for each query and output."
        ],
        "power bi": [
            "Learn Power BI interface, data import, and data cleaning.",
            "Create relationships between tables and basic DAX measures.",
            "Design charts, slicers, cards, and filters.",
            "Build a complete dashboard for business insights.",
            "Explain the dashboard findings in a short report."
        ],
        "programming": [
            "Learn programming fundamentals: variables, conditions, loops, functions, and arrays.",
            "Practice problem-solving questions daily.",
            "Understand debugging, error handling, and clean code style.",
            "Build small console-based applications.",
            "Move to a real-world project related to your career goal."
        ],
        "dsa": [
            "Learn arrays, strings, linked lists, stacks, and queues.",
            "Understand searching, sorting, recursion, trees, and graphs.",
            "Practice coding problems from easy to medium level.",
            "Analyze time and space complexity for each solution.",
            "Use DSA concepts in a mini project or interview preparation."
        ],
        "dbms": [
            "Learn entities, attributes, keys, relationships, and ER diagrams.",
            "Understand normalization, constraints, joins, and transactions.",
            "Create tables and relationships using MySQL or SQLite.",
            "Build a mini database system such as library, ride-sharing, or ecommerce.",
            "Document schema, queries, outputs, and ER diagram."
        ],
        "oop": [
            "Learn classes, objects, constructors, methods, and attributes.",
            "Understand inheritance, polymorphism, abstraction, and encapsulation.",
            "Practice OOP programs using Java or Python.",
            "Build a mini project using proper class design.",
            "Explain how OOP improves maintainability and reuse."
        ],
        "html": [
            "Learn HTML structure, tags, forms, tables, and semantic elements.",
            "Practice building simple web pages.",
            "Combine HTML with CSS for layout and styling.",
            "Build a portfolio or landing page.",
            "Make the page responsive and publish it online."
        ],
        "css": [
            "Learn selectors, box model, colors, fonts, spacing, and layouts.",
            "Practice Flexbox, Grid, transitions, and responsive design.",
            "Recreate simple website sections from references.",
            "Build a polished landing page.",
            "Improve UI with hover effects and mobile responsiveness."
        ],
        "javascript": [
            "Learn variables, functions, arrays, objects, DOM, and events.",
            "Practice form validation and interactive UI behavior.",
            "Understand fetch API and basic asynchronous programming.",
            "Build a small interactive web application.",
            "Connect frontend logic with backend/API basics."
        ],
        "react": [
            "Learn components, props, state, and events.",
            "Understand hooks like useState and useEffect.",
            "Build reusable UI components and routes.",
            "Create a mini frontend project with API data.",
            "Deploy the project and document its features."
        ],
        "backend": [
            "Learn server-side basics, APIs, routes, and request/response flow.",
            "Practice Flask, Django, Node.js, or FastAPI basics.",
            "Connect backend with a database.",
            "Build authentication and CRUD operations.",
            "Deploy the backend and test API endpoints."
        ],
        "database": [
            "Learn relational database concepts and table design.",
            "Practice SQL queries, joins, constraints, and indexes.",
            "Connect a database with a web or Python application.",
            "Build CRUD operations for real data.",
            "Backup, document, and explain the database schema."
        ],
        "apis": [
            "Learn what APIs are and how HTTP methods work.",
            "Practice GET, POST, PUT, DELETE requests.",
            "Build simple REST APIs using Flask/FastAPI/Node.js.",
            "Connect API with frontend and database.",
            "Test APIs using Postman and document endpoints."
        ],
        "system design": [
            "Learn client-server architecture, scalability, caching, and load balancing.",
            "Understand databases, APIs, queues, and microservices basics.",
            "Study common designs like URL shortener, chat app, and ecommerce.",
            "Draw architecture diagrams for your own project.",
            "Explain trade-offs clearly in interviews or reports."
        ],
        "cloud": [
            "Learn cloud basics: compute, storage, networking, and deployment.",
            "Explore AWS/Azure/GCP beginner services.",
            "Deploy a simple web app or ML app to the cloud.",
            "Understand security, cost, and monitoring basics.",
            "Document the cloud architecture and deployment steps."
        ],
        "linux": [
            "Learn Linux commands, file system, permissions, and process management.",
            "Practice terminal navigation and shell scripting basics.",
            "Use Linux for development, deployment, and server tasks.",
            "Host a small app or service on a Linux environment.",
            "Document commands and troubleshooting steps."
        ],
        "docker": [
            "Learn containers, images, Dockerfile, and docker-compose basics.",
            "Containerize a simple Python or web application.",
            "Run services locally using Docker Compose.",
            "Push an image to Docker Hub.",
            "Explain how Docker improves reproducibility and deployment."
        ],
        "kubernetes": [
            "Learn pods, deployments, services, and clusters.",
            "Understand container orchestration basics.",
            "Deploy a simple containerized application.",
            "Practice scaling, rolling updates, and service exposure.",
            "Document the Kubernetes workflow with diagrams."
        ],
        "ci/cd": [
            "Learn version control and automated build/test/deploy pipeline concepts.",
            "Create a GitHub repository with proper structure.",
            "Set up GitHub Actions or another CI/CD tool.",
            "Automate testing and deployment for a small app.",
            "Explain how CI/CD reduces manual errors."
        ],
        "networking": [
            "Learn IP addresses, DNS, HTTP/HTTPS, routing, and ports.",
            "Understand OSI/TCP-IP models and common protocols.",
            "Practice basic network troubleshooting commands.",
            "Apply networking concepts in cloud/security projects.",
            "Prepare notes with diagrams for each concept."
        ],
        "security": [
            "Learn CIA triad, authentication, authorization, and common threats.",
            "Study OWASP basics and secure coding practices.",
            "Practice vulnerability identification in sample systems.",
            "Build a small security checklist for your application.",
            "Document risks, controls, and mitigation steps."
        ],
        "ethical hacking": [
            "Learn legal and ethical boundaries first.",
            "Understand reconnaissance, scanning, vulnerability analysis, and reporting.",
            "Practice only in labs like DVWA or TryHackMe-style environments.",
            "Create a vulnerability report with evidence and remediation.",
            "Focus on defensive learning and security awareness."
        ],
        "blockchain": [
            "Learn blockchain basics, blocks, hashing, consensus, and wallets.",
            "Understand smart contracts and decentralized applications.",
            "Practice Solidity or Web3 basics.",
            "Build a simple smart contract project.",
            "Explain use case, risks, and limitations."
        ],
        "solidity": [
            "Learn Solidity syntax, functions, mappings, structs, and events.",
            "Understand smart contract deployment and testing.",
            "Practice writing simple contracts.",
            "Build a small DApp with frontend connection.",
            "Audit your contract for common vulnerabilities."
        ],
        "web3": [
            "Learn wallets, providers, contracts, transactions, and gas fees.",
            "Connect frontend app with blockchain wallet.",
            "Read and write data from a smart contract.",
            "Build a small DApp workflow.",
            "Explain blockchain limitations and user experience issues."
        ],
        "figma": [
            "Learn frames, components, colors, typography, and auto layout.",
            "Design wireframes for a simple application.",
            "Create interactive prototypes.",
            "Convert design into a clean UI screen.",
            "Collect feedback and improve usability."
        ],
        "ui design": [
            "Learn layout, spacing, color theory, typography, and visual hierarchy.",
            "Study good website/app UI references.",
            "Design screens for a real project.",
            "Create reusable components and design system basics.",
            "Present before-and-after UI improvements."
        ],
        "ux research": [
            "Learn user personas, journey maps, interviews, and usability testing.",
            "Identify user pain points for a chosen problem.",
            "Create user flows and low-fidelity wireframes.",
            "Test with sample users and collect feedback.",
            "Improve the design based on evidence."
        ],
        "communication": [
            "Practice clear speaking, listening, and professional writing.",
            "Prepare short self-introductions and project explanations.",
            "Improve presentation structure using problem-solution-result format.",
            "Record yourself and improve confidence.",
            "Apply communication in interviews and project demos."
        ],
        "business analysis": [
            "Learn requirements gathering, stakeholder analysis, and business processes.",
            "Practice writing functional and non-functional requirements.",
            "Create use cases, user stories, and process diagrams.",
            "Analyze a real business problem and suggest a solution.",
            "Prepare a short business requirement document."
        ],
        "product management": [
            "Learn product lifecycle, user needs, roadmap, and prioritization.",
            "Study market research and competitor analysis basics.",
            "Write problem statements, user stories, and feature priorities.",
            "Create a simple product roadmap.",
            "Present product decisions with reasons and success metrics."
        ],
        "manual testing": [
            "Learn test cases, test scenarios, severity, priority, and bug reports.",
            "Practice testing a sample web application.",
            "Write test cases for login, forms, payment, and dashboard flows.",
            "Create bug reports with screenshots and reproduction steps.",
            "Prepare a testing summary report."
        ],
        "selenium": [
            "Learn browser automation basics and locators.",
            "Write simple Selenium scripts for forms and buttons.",
            "Automate test cases for a sample website.",
            "Integrate tests into a small project.",
            "Document test results and limitations."
        ],
        "automation testing": [
            "Learn automation testing concepts and when to automate.",
            "Choose a tool like Selenium or Playwright.",
            "Automate repeated test cases.",
            "Run tests and generate reports.",
            "Compare manual and automated testing benefits."
        ],
        "test cases": [
            "Learn how to write clear test scenarios and test cases.",
            "Define input, expected output, actual output, and status.",
            "Create test cases for a project module.",
            "Execute tests and record defects.",
            "Summarize coverage and improvement areas."
        ],
        "java": [
            "Learn Java syntax, classes, objects, and methods.",
            "Practice OOP concepts, exception handling, and collections.",
            "Build console-based Java applications.",
            "Connect Java with database basics if needed.",
            "Document your Java project and explain OOP usage."
        ],
        "kotlin": [
            "Learn Kotlin syntax, functions, classes, and null safety.",
            "Practice Android basics with Kotlin.",
            "Build simple screens and navigation.",
            "Connect app with Firebase or local storage.",
            "Test and document the mobile app."
        ],
        "flutter": [
            "Learn Dart basics and Flutter widgets.",
            "Understand layouts, state management, forms, and navigation.",
            "Build a simple mobile app UI.",
            "Connect the app with API or Firebase.",
            "Package and document the app features."
        ],
        "android": [
            "Learn Android project structure and UI components.",
            "Practice activities, fragments, intents, and permissions.",
            "Store data using SQLite/Firebase.",
            "Build a small Android application.",
            "Test the app and document screenshots."
        ],
        "firebase": [
            "Learn Firebase Authentication, Firestore, and Storage basics.",
            "Connect Firebase with a web or mobile app.",
            "Implement login and data saving.",
            "Add rules and basic security.",
            "Deploy/test and document Firebase usage."
        ],
        "big data": [
            "Learn big data concepts, volume, velocity, variety, and distributed systems.",
            "Understand Hadoop/Spark basics at a conceptual level.",
            "Practice handling large datasets with PySpark if possible.",
            "Build a simple big data processing workflow.",
            "Explain where big data is useful and where it is not."
        ],
        "research skills": [
            "Learn how to search papers using IEEE, ACM, Google Scholar, and arXiv.",
            "Read abstracts, methodology, results, and research gaps.",
            "Prepare literature review notes.",
            "Define a problem statement and objectives.",
            "Write a short research summary with proper references."
        ],
        "mathematics": [
            "Revise algebra, linear algebra, probability, and calculus basics.",
            "Connect math concepts with AI/ML applications.",
            "Practice mathematical problems using examples.",
            "Apply math to model evaluation or optimization.",
            "Create notes explaining formulas in simple language."
        ]
    }

    for keyword, steps in course_step_map.items():
        if keyword in course_lower:
            return steps

    return [
        f"Understand the fundamentals of {course_name} and why it matters for {career_name}.",
        f"Learn the core concepts, tools, and terminology used in {course_name}.",
        f"Practice small exercises and examples related to {course_name}.",
        f"Build a mini project using {course_name} for your {career_name} roadmap.",
        f"Revise, document your learning, and add the project/outcome to your resume."
    ]

# ============================================================
# LOGIN AND REGISTER SYSTEM
# ============================================================

def render_auth_page():

    st.markdown(
        """
        <div style="
            max-width:650px;
            margin:30px auto 20px auto;
            text-align:center;
        ">
            <div style="font-size:54px;">🎓</div>
            <h1 style="margin-bottom:5px;">EduXAgent</h1>
            <p style="font-size:17px;">
                Secure access to your personalized white-box learning platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    left_space, auth_col, right_space = st.columns([1.5, 2, 1.5])

    with auth_col:

        login_tab, register_tab = st.tabs([
            "🔐 Login",
            "📝 Register"
        ])

        # ---------------- LOGIN ----------------

        with login_tab:

            st.markdown("### Welcome Back")

            with st.form("login_form"):

                email = st.text_input(
                    "Email Address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                login_button = st.form_submit_button(
                    "🔐 Login to EduXAgent",
                    use_container_width=True
                )

                if login_button:

                    if not email or not password:
                        st.warning("Please enter your email and password.")

                    else:

                        success, user, message = login_user(
                            email,
                            password
                        )

                        if success:

                            st.session_state.logged_in = True
                            st.session_state.user_id = user["user_id"]
                            st.session_state.user_name = user["name"]
                            st.session_state.user_email = user["email"]

                            st.success(
                                f"Welcome back, {user['name']}!"
                            )

                            st.rerun()

                        else:
                            st.error(message)

        # ---------------- REGISTER ----------------

        with register_tab:

            st.markdown("### Create Your Account")

            with st.form("register_form"):

                name = st.text_input(
                    "Full Name",
                    placeholder="Enter your full name"
                )

                register_email = st.text_input(
                    "Email Address",
                    placeholder="Enter your email",
                    key="register_email"
                )

                register_password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Create a strong password",
                    key="register_password"
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password",
                    placeholder="Enter password again"
                )

                register_button = st.form_submit_button(
                    "📝 Create Account",
                    use_container_width=True
                )

                if register_button:

                    if (
                        not name
                        or not register_email
                        or not register_password
                        or not confirm_password
                    ):
                        st.warning("Please complete all fields.")

                    elif len(register_password) < 8:
                        st.error(
                            "Password must contain at least 8 characters."
                        )

                    elif not any(
                        char.isupper()
                        for char in register_password
                    ):
                        st.error(
                            "Password must contain an uppercase letter."
                        )

                    elif not any(
                        char.islower()
                        for char in register_password
                    ):
                        st.error(
                            "Password must contain a lowercase letter."
                        )

                    elif not any(
                        char.isdigit()
                        for char in register_password
                    ):
                        st.error(
                            "Password must contain a number."
                        )

                    elif register_password != confirm_password:
                        st.error("Passwords do not match.")

                    else:

                        success, message = register_user(
                            name,
                            register_email,
                            register_password
                        )

                        if success:
                            st.success(
                                "Account created successfully. "
                                "You can now login."
                            )
                        else:
                            st.error(message)


# ============================================================
# PROTECT THE APPLICATION
# ============================================================

if not st.session_state.logged_in:
    render_auth_page()
    st.stop()

# --------------------------------
# Page Navigation State
# --------------------------------

if "page" not in st.session_state:
    st.session_state.page = "home"


# --------------------------------
# Home Page
# --------------------------------

if st.session_state.page == "home":

    render_top_bar("Home")
    render_home_content()

    st.write("")

    col_a, col_b, col_c = st.columns([1, 1.2, 1])

    with col_b:
        if st.button("🚀 Get Started", use_container_width=True):
            st.session_state.page = "profile"
            st.rerun()

    st.stop()


# --------------------------------
# Profile / Main App Page
# --------------------------------

if st.session_state.page == "profile":

    if st.button("🏠 Back to Home", key="profile_back_home_btn"):
        st.session_state.page = "home"
        st.rerun()

    render_top_bar("Profile")

    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-title">🎓 EduXAgent Dashboard</div>
            <div class="hero-subtitle">
                🧠 Transparent Personalized Learning Path Generator
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )



    # --------------------------------
    # Student Profile Setup - Main Page Dropdowns
    # --------------------------------

    st.markdown('<div class="section-title">👤 Student Profile Setup</div>', unsafe_allow_html=True)

    with st.container():

        st.markdown(
            """
            <div class="profile-setup-card">
                <div class="section-chip">Student setup</div>
                <h2 style="margin-top:0;color:#F8FAFC;">🎯 Choose Your Career Path</h2>
                <p>Select your career goal, interests, and skill scores below. EduXAgent will generate a transparent white-box learning path with course reasons and project suggestions.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        career_options = [
            "🤖 Suggest Career For Me",
            "Data Scientist",
            "ML Engineer",
            "AI Researcher",
            "Data Engineer",
            "Data Analyst",
            "Business Analyst",
            "Software Developer",
            "Full Stack Developer",
            "Backend Developer",
            "Frontend Developer",
            "Cloud Engineer",
            "DevOps Engineer",
            "Cyber Security Analyst",
            "Network Engineer",
            "Blockchain Developer",
            "Mobile App Developer",
            "AI Product Manager",
            "UI/UX Designer",
            "Software Tester",
            "Custom Career Goal"
        ]

        input_col1, input_col2 = st.columns(2)

        with input_col1:

            cgpa = st.slider(
                "🎓 CGPA",
                0.0,
                10.0,
                7.0,
                key="main_cgpa"
            )

            career_goal = st.selectbox(
                "🎯 Select Career Goal",
                career_options,
                index=0,
                key="main_career_goal"
            )

            if career_goal == "Custom Career Goal":
                career_goal = st.text_input(
                    "✍️ Enter Your Career Goal",
                    key="custom_career_goal"
                )

        with input_col2:

            student_interests = st.multiselect(
                "💡 Areas of Interest",
                [
                    "Artificial Intelligence",
                    "Machine Learning",
                    "Data Science",
                    "Deep Learning",
                    "Software Development",
                    "Web Development",
                    "Cyber Security",
                    "Cloud Computing",
                    "DevOps",
                    "Data Analytics",
                    "Research",
                    "Mobile App Development",
                    "Blockchain",
                    "UI/UX Design",
                    "Networking"
                ],
                key="main_student_interests"
            )

    # --------------------------------
    # Dynamic Skill Mapping
    # --------------------------------

    career_subjects = {

        "Data Scientist": [
            "Python",
            "Statistics",
            "Machine Learning",
            "Data Visualization"
        ],

        "ML Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "MLOps"
        ],

        "AI Researcher": [
            "Python",
            "Mathematics",
            "Deep Learning",
            "Research Skills"
        ],

        "Data Analyst": [
            "Excel",
            "SQL",
            "Statistics",
            "Power BI"
        ],

        "Data Engineer": [
            "Python",
            "SQL",
            "Big Data",
            "Cloud"
        ],

        "Software Developer": [
            "Programming",
            "DSA",
            "DBMS",
            "OOP"
        ],

        "Full Stack Developer": [
            "HTML/CSS",
            "JavaScript",
            "Backend",
            "Database"
        ],

        "Backend Developer": [
            "Python",
            "APIs",
            "Database",
            "System Design"
        ],

        "Frontend Developer": [
            "HTML",
            "CSS",
            "JavaScript",
            "React"
        ],

        "Cyber Security Analyst": [
            "Networking",
            "Linux",
            "Security",
            "Ethical Hacking"
        ],

        "Cloud Engineer": [
            "Cloud Computing",
            "Linux",
            "Networking",
            "DevOps"
        ],

        "Network Engineer": [
            "Networking",
            "Routing & Switching",
            "Linux",
            "Network Security"
        ],

        "Blockchain Developer": [
            "Blockchain",
            "Solidity",
            "Smart Contracts",
            "Web3"
        ],

        "Mobile App Developer": [
            "Java/Kotlin",
            "Flutter",
            "Android",
            "Firebase"
        ],

        "AI Product Manager": [
            "AI Fundamentals",
            "Product Management",
            "Business Analysis",
            "Communication"
        ],

        "Software Tester": [
            "Manual Testing",
            "Automation Testing",
            "Selenium",
            "Test Cases"
        ],

        "DevOps Engineer": [
            "Linux",
            "Docker",
            "Kubernetes",
            "CI/CD"
        ],

        "UI/UX Designer": [
            "UI Design",
            "UX Research",
            "Figma",
            "Prototyping"
        ]
    }

    # --------------------------------
    # Dynamic Skill Sliders - Main Page
    # --------------------------------

    skill_scores = {}

    if career_goal in career_subjects:

        st.markdown('<div class="section-title">🧪 Skill Assessment</div>', unsafe_allow_html=True)

        skill_columns = st.columns(2)

        for index, skill in enumerate(career_subjects[career_goal]):

            with skill_columns[index % 2]:

                skill_scores[skill] = st.slider(
                    f"{skill} Score",
                    0,
                    100,
                    60,
                    key=f"main_skill_{skill}"
                )

    elif career_goal == "🤖 Suggest Career For Me":

        st.info(
            "🤖 Select your interests and click Generate Learning Path. EduXAgent will suggest a suitable career for you."
        )

        default_skills = [
            "Python",
            "Communication",
            "Problem Solving",
            "Analytical Thinking"
        ]

        st.markdown('<div class="section-title">🧪 General Skill Assessment</div>', unsafe_allow_html=True)

        skill_columns = st.columns(2)

        for index, skill in enumerate(default_skills):

            with skill_columns[index % 2]:

                skill_scores[skill] = st.slider(
                    f"{skill} Score",
                    0,
                    100,
                    60,
                    key=f"main_skill_{skill}"
                )

    # --------------------------------
    # Student Dictionary
    # --------------------------------

    student = {
        "cgpa": cgpa,
        "career_goal": career_goal,
        "interests": student_interests,
        "skills": skill_scores
    }


   


    # --------------------------------
    # Generate Button
    # --------------------------------

    if st.button("🚀 Generate Learning Path", use_container_width=True):

        learning_level = predict_learning_level(student)

        learner_result = learner_agent.analyze_student(student)

        skill_gaps = skill_gap_agent.identify_skill_gap(student)

        # -----------------------------
        # Career Recommendation
        # -----------------------------

        if career_goal == "🤖 Suggest Career For Me":

            recommendation = (
                career_recommendation_agent
                .recommend_career(student)
            )

            career_goal = recommendation["career"]

        # -----------------------------
        # Required Skills
        # -----------------------------

        required_skills = career_agent.get_required_skills(
            career_goal
        )

        # -----------------------------
        # Career Match Score
        # -----------------------------

        match_score = career_match_agent.calculate_match(
            student,
            required_skills
        )

        # -----------------------------
        # Learning Path
        # -----------------------------

        learning_path = (
            learning_path_agent
            .generate_learning_path(student)
        )

        roadmap = roadmap_agent.generate_roadmap(
            career_goal
        )

        explanation = explanation_agent.generate_explanation(
            student,
            learning_path
        )

        whitebox_rows = whitebox_explanation_agent.generate_whitebox_table(
            student,
            learning_path
        )

        # -----------------------------
        # Save everything in Session State
        # -----------------------------

        st.session_state.generated = True
        st.session_state.dashboard_section = "📊 Analysis"

        st.session_state.cgpa = cgpa
        st.session_state.skill_scores = skill_scores
        st.session_state.student_interests = student_interests
        st.session_state.learning_level = learning_level
        st.session_state.learner_result = learner_result
        st.session_state.skill_gaps = skill_gaps
        st.session_state.required_skills = required_skills
        st.session_state.match_score = match_score
        st.session_state.learning_path = learning_path
        st.session_state.roadmap = roadmap
        st.session_state.explanation = explanation
        st.session_state.career_goal = career_goal
        st.session_state.whitebox_rows = whitebox_rows

        st.session_state.page = "dashboard"
        st.rerun()


# --------------------------------
# Display Results
# --------------------------------

if st.session_state.page == "dashboard" and st.session_state.generated:

    cgpa = st.session_state.cgpa
    skill_scores = st.session_state.skill_scores
    student_interests = st.session_state.student_interests

    learning_level = st.session_state.learning_level
    learner_result = st.session_state.learner_result
    skill_gaps = st.session_state.skill_gaps
    required_skills = st.session_state.required_skills
    match_score = st.session_state.match_score
    learning_path = st.session_state.learning_path
    roadmap = st.session_state.roadmap
    explanation = st.session_state.explanation
    career_goal = st.session_state.career_goal

    back_col, empty_col = st.columns([1.2, 8.8])

    with back_col:
        if st.button(
            "⬅️ Back",
            key="back_profile_btn",
            use_container_width=True
        ):
            st.session_state.page = "profile"
            st.rerun()

    render_top_bar("Dashboard")

    skill_average = (
        sum(skill_scores.values()) / len(skill_scores)
        if len(skill_scores) > 0
        else 0
    )

    temp_readiness_score = (
        (cgpa * 10 * 0.3)
        + (skill_average * 0.5)
    )

    readiness_percent = max(0, min(100, int(temp_readiness_score)))
    readiness_status = "Improving" if readiness_percent < 80 else "Industry Ready"

    dashboard_html = f'<div class="dashboard-hero">' \
        f'<div class="dashboard-badge">✨ Transparent Dashboard</div>' \
        f'<div class="dashboard-title">EduXAgent Results Dashboard</div>' \
        f'<div class="dashboard-subtitle">View your learning summary, skill gaps, recommended courses, projects, reports, and analytics in one clean white-box dashboard.</div>' \
        f'<div class="readiness-strip">' \
        f'<div class="readiness-icons">📈 🎓</div>' \
        f'<div><div class="readiness-title">Career Readiness</div>' \
        f'<div class="progress-track"><div class="progress-fill" style="width:{readiness_percent}%;"></div></div>' \
        f'<div class="readiness-note">Keep learning and building to reach your goal!</div></div>' \
        f'<div class="readiness-score">{readiness_percent}/100</div>' \
        f'<div class="readiness-level">{learning_level}</div>' \
        f'<div class="readiness-status">↗ {readiness_status}</div>' \
        f'</div></div>'

    st.markdown(dashboard_html, unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)

    with s1:
        st.markdown(f'<div class="stat-card"><div class="stat-icon">🎓</div><div class="stat-label">Learning Level</div><div class="stat-value">{learning_level}</div></div>', unsafe_allow_html=True)
    with s2:
        st.markdown(f'<div class="stat-card"><div class="stat-icon">🎯</div><div class="stat-label">Career Match</div><div class="stat-value">{match_score}%</div></div>', unsafe_allow_html=True)
    with s3:
        st.markdown(f'<div class="stat-card"><div class="stat-icon">📚</div><div class="stat-label">Courses</div><div class="stat-value">{len(learning_path["recommended_courses"])}</div></div>', unsafe_allow_html=True)
    with s4:
        st.markdown(f'<div class="stat-card"><div class="stat-icon">🚀</div><div class="stat-label">Readiness</div><div class="stat-value">{readiness_percent}/100</div></div>', unsafe_allow_html=True)

    st.write("")

    # Clickable dashboard navigation cards

    q1, q2, q3, q4, q5 = st.columns(5)

    quick_cards = [
        (q1, "📊 Dashboard", "Overview of learning summary and key insights.", "📊 Analysis", "quick_dashboard_card"),
        (q2, "📚 Learning", "Personalized paths and course recommendations.", "📚 Learning Path", "quick_learning_card"),
        (q3, "🚀 Projects", "Project ideas based on your skills and goal.", "🚀 Projects", "quick_projects_card"),
        (q4, "📈 Analytics", "Progress, acceptance and confidence trends.", "📈 Analytics", "quick_analytics_card"),
        (q5, "🤖 AI Mentor", "Ask guidance from your AI learning mentor.", "🤖 AI Mentor", "quick_mentor_card")
    ]

    for q_col, q_title, q_text, q_target, q_key in quick_cards:
        with q_col:
            if st.button(q_title, use_container_width=True, key=q_key):
                if q_target == "🤖 AI Mentor":
                    st.session_state.show_ai_mentor = True
                else:
                    st.session_state.dashboard_section = q_target
                st.rerun()

            st.markdown(
                f'''<div class="quick-card" style="min-height:105px;padding:18px;margin-top:8px;">
                    <div class="quick-title" style="font-size:17px;">{q_title}</div>
                    <div class="quick-text">{q_text}</div>
                </div>''',
                unsafe_allow_html=True
            )

    st.write("")

    # -----------------------------
    # SECTION 1: ANALYSIS
    # -----------------------------

    if st.session_state.dashboard_section == "📊 Analysis":

        st.markdown('<div class="section-title">📊 Learner Analysis</div>', unsafe_allow_html=True)

        col_strength, col_weakness = st.columns(2)

        with col_strength:
            st.markdown("### 💪 Strengths")
            if learner_result["strengths"]:
                for strength in learner_result["strengths"]:
                    st.success(f"✅ {strength}")
            else:
                st.info("No strong skills identified yet.")

        with col_weakness:
            st.markdown("### ⚠️ Weaknesses")
            if learner_result["weaknesses"]:
                for weakness in learner_result["weaknesses"]:
                    st.warning(f"⚠️ {weakness}")
            else:
                st.success("No major weaknesses found.")

        st.markdown("### ⚠️ Skill Gap Analysis")

        for skill, score in skill_scores.items():
            if score < 40:
                st.error(f"🔴 {skill} — Critical ({score}/100)")
            elif score < 70:
                st.warning(f"🟡 {skill} — Moderate ({score}/100)")
            else:
                st.success(f"🟢 {skill} — Strong ({score}/100)")

        left, right = st.columns([1, 1])

        with left:
            st.markdown("### 🎯 Career Goal")
            st.info(career_goal)

        with right:
            st.markdown("### 🎯 Required Industry Skills")
            st.info(", ".join(required_skills))

        render_match_formula(match_score, skill_scores, required_skills)
        render_confidence_explanation(cgpa, match_score, skill_scores, required_skills)

        st.markdown("### 🧠 White-Box Recommendation Explanation")
        whitebox_rows = st.session_state.whitebox_rows

        if whitebox_rows:
            st.dataframe(whitebox_rows, use_container_width=True)
        else:
            st.success("No weak skills found. Advanced project recommendation is given.")

        with st.expander("🤖 Agent Execution Trace", expanded=False):
            trace_items = [
                "LearnerAgent analyzed the student's skill scores and performance level.",
                "SkillGapAgent identified weak skills below the required threshold.",
                "CareerAgent compared the selected career goal with required industry skills.",
                "LearningPathAgent recommended courses only for weak skills.",
                "RoadmapAgent generated a month-wise personalized learning roadmap.",
                "ProjectAgent recommended projects based on career readiness score.",
                "ExplanationAgent generated human-readable decision explanations."
            ]
            for item in trace_items:
                st.success(item)

        with st.expander("✅ Explainable Decision Trace", expanded=False):
            for item in explanation:
                st.write(f"✅ {item}")

    # -----------------------------
    # SECTION 2: LEARNING PATH
    # -----------------------------

    elif st.session_state.dashboard_section == "📚 Learning Path":

        st.markdown('<div class="section-title">📚 Choose a Course to Learn</div>', unsafe_allow_html=True)

        st.markdown(
            '<div style="text-align:center;"><span class="pill-heading">Click any recommended course to view its own roadmap</span></div>',
            unsafe_allow_html=True
        )

        recommended_courses = learning_path["recommended_courses"]

        if recommended_courses:

            selected_course = render_clickable_course_selector(recommended_courses)
            st.session_state.selected_course = selected_course
            st.session_state.selected_learning_course = selected_course

            st.success(f"📘 Selected Course: {selected_course}")

            render_course_reason_card(
                selected_course,
                skill_scores,
                career_goal,
                required_skills
            )

            st.markdown(
                f'<div class="section-title">🧭 Personalized Steps for {selected_course}</div>',
                unsafe_allow_html=True
            )

            course_steps = generate_course_steps(
                selected_course,
                career_goal
            )

            for i, step in enumerate(course_steps, start=1):
                st.markdown(
                    f'<div class="roadmap-card"><h3>🚀 Step {i}</h3><p>{step}</p></div>',
                    unsafe_allow_html=True
                )

            with st.expander("📚 View explanation for all recommended courses", expanded=False):
                course_cols = st.columns(2)

                for idx, course in enumerate(recommended_courses):
                    with course_cols[idx % 2]:
                        render_course_reason_card(
                            course,
                            skill_scores,
                            career_goal,
                            required_skills
                        )

        else:
            st.info("No recommended courses found for this profile.")

        st.markdown('<div class="section-title">🗺️ Full Personalized Career Roadmap</div>', unsafe_allow_html=True)
        render_visual_career_roadmap(career_goal)

    # -----------------------------
    # SECTION 3: PROJECTS
    # -----------------------------

    elif st.session_state.dashboard_section == "🚀 Projects":

        progress = st.session_state.get("progress", 0)

        readiness_score = (
            (cgpa * 10 * 0.3)
            + (skill_average * 0.5)
            + ((progress * 100) * 0.2)
        )

        st.markdown('<div class="section-title">🎯 Career Readiness Score</div>', unsafe_allow_html=True)
        st.metric("Readiness Score", f"{int(readiness_score)}/100")
        st.progress(readiness_score / 100)

        if readiness_score >= 80:
            st.success("🟢 Industry Ready")
        elif readiness_score >= 60:
            st.warning("🟡 Needs More Practice")
        else:
            st.error("🔴 Beginner Level")

        recommended_projects = project_agent.recommend_projects(career_goal, readiness_score)

        st.markdown('<div class="section-title">🚀 Industry Project Suggestions</div>', unsafe_allow_html=True)

        project_cols = st.columns(3)
        for idx, project in enumerate(recommended_projects):
            with project_cols[idx % 3]:
                st.markdown(
                    f'<div class="project-card"><h3>🚀 {project}</h3><p>Recommended based on your readiness score and career path.</p></div>',
                    unsafe_allow_html=True
                )

        st.markdown("### 📈 Learning Progress Tracker")

        recommended_courses = learning_path["recommended_courses"]
        completed_courses = []

        for course in recommended_courses:
            completed = st.checkbox(
                f"Completed: {course}",
                key=f"progress_{course}"
            )

            if completed:
                completed_courses.append(course)

        st.session_state.completed_courses = completed_courses

        total_courses = len(recommended_courses)
        completed_count = len(completed_courses)

        progress = (
            completed_count / total_courses
            if total_courses > 0
            else 0
        )

        st.session_state.progress = progress

        st.progress(progress)

        st.success(
            f"Progress: {completed_count}/{total_courses} courses completed ({int(progress * 100)}%)"
        )

        readiness_score = (
            (cgpa * 10 * 0.3)
            + (skill_average * 0.5)
            + ((progress * 100) * 0.2)
        )

        st.markdown("### 🧾 Student Feedback")

        star_options = [
            "⭐",
            "⭐⭐",
            "⭐⭐⭐",
            "⭐⭐⭐⭐",
            "⭐⭐⭐⭐⭐"
        ]

        selected_stars = st.radio(
            "How much do you trust this recommendation?",
            star_options,
            index=2,
            key="trust_score_stars",
            horizontal=True
        )

        trust_score = star_options.index(selected_stars) + 1

        accepted = st.radio(
            "Will you follow this learning path?",
            ["Yes", "No", "Maybe"],
            key="accepted_choice",
            horizontal=True
        )

        st.success(
            f"Trust Rating: {selected_stars} ({trust_score}/5) | Recommendation Acceptance: {accepted}"
        )

        if st.button("💾 Save Recommendation", use_container_width=True):

            selected_course_to_save = st.session_state.get(
                "selected_learning_course",
                recommended_courses[0] if recommended_courses else ""
            )

            completed_courses_to_save = st.session_state.get(
                "completed_courses",
                []
            )

            total_courses = len(recommended_courses)

            if total_courses > 0:
                progress_percent_to_save = int(
                    (len(completed_courses_to_save) / total_courses) * 100
                )
            else:
                progress_percent_to_save = 0

            save_recommendation(
                st.session_state.user_id,
                career_goal,
                learning_level,
                match_score,
                readiness_score,
                recommended_courses,
                recommended_projects,
                trust_score,
                accepted,
                selected_course_to_save,
                completed_courses_to_save,
                progress_percent_to_save
            )

            st.success("Recommendation saved successfully!")

        pdf_report = create_pdf_report(
            career_goal,
            learning_level,
            match_score,
            skill_scores,
            learning_path,
            roadmap,
            recommended_projects,
            explanation
        )

        st.download_button(
            label="📄 Download Personalized Report",
            data=pdf_report,
            file_name="EduXAgent_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    # -----------------------------
    # SECTION 4: ANALYTICS
    # -----------------------------

    elif st.session_state.dashboard_section == "📈 Analytics":

        st.markdown('<div class="section-title">📊 EduXAgent Analytics Dashboard</div>', unsafe_allow_html=True)

        history = fetch_recommendations(st.session_state.user_id)

        if history:
            df = pd.DataFrame(
                history,
                columns=[
                    "Date",
                    "Career Goal",
                    "Learning Level",
                    "Match Score",
                    "Readiness Score",
                    "Recommended Courses",
                    "Recommended Projects",
                    "Trust Score",
                    "Acceptance",
                    "Selected Course",
                    "Completed Courses",
                    "Progress %"
                ]
            )

            avg_match_score = df["Match Score"].mean()
            avg_readiness_score = df["Readiness Score"].mean()
            avg_trust_score = df["Trust Score"].mean()

            current_confidence, _, _, _ = calculate_confidence_score(
                cgpa,
                match_score,
                skill_scores,
                required_skills
            )

            a1, a2, a3, a4 = st.columns(4)
            with a1:
                st.metric("Average Match", f"{avg_match_score:.0f}%")
            with a2:
                st.metric("Average Readiness", f"{avg_readiness_score:.0f}/100")
            with a3:
                st.metric("Average Trust", f"{avg_trust_score:.1f}/5")
            with a4:
                st.metric("Current Confidence", f"{current_confidence}%")

            c1, c2 = st.columns(2)

            with c1:
                acceptance_counts = df["Acceptance"].value_counts().reset_index()
                acceptance_counts.columns = ["Acceptance", "Count"]
                fig = px.pie(
                    acceptance_counts,
                    names="Acceptance",
                    values="Count",
                    title="Recommendation Acceptance"
                )
                st.plotly_chart(fig, use_container_width=True)

            with c2:
                career_counts = df["Career Goal"].value_counts().reset_index().head(5)
                career_counts.columns = ["Career Goal", "Count"]
                fig2 = px.bar(
                    career_counts,
                    x="Career Goal",
                    y="Count",
                    title="Top Recommended Careers"
                )
                st.plotly_chart(fig2, use_container_width=True)

            fig3 = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=current_confidence,
                    title={"text": "Current Recommendation Confidence"},
                    gauge={"axis": {"range": [0, 100]}}
                )
            )
            st.plotly_chart(fig3, use_container_width=True)

            with st.expander("📚 Recommendation History Table", expanded=False):
                st.dataframe(df, use_container_width=True)

            st.markdown("### 📚 Your Saved Recommendation History")

            for index, row in df.iterrows():

                with st.expander(
                    f"📌 {row['Career Goal']} | {row['Date']} | Progress: {row['Progress %']}%",
                    expanded=False
                ):

                    st.info(f"🎯 Career Goal: {row['Career Goal']}")
                    st.success(f"📘 Selected Course: {row['Selected Course']}")
                    st.warning(f"📈 Progress: {row['Progress %']}%")

                    st.markdown("#### ✅ Completed Courses")

                    if row["Completed Courses"]:
                        for course in str(row["Completed Courses"]).split(","):
                            if course.strip():
                                st.write(f"✅ {course.strip()}")
                    else:
                        st.write("No courses completed yet.")

                    st.markdown("#### 📚 Recommended Courses")
                    for course in str(row["Recommended Courses"]).split(","):
                        if course.strip():
                            st.write(f"📘 {course.strip()}")

                    st.markdown("#### 🚀 Recommended Projects")
                    for project in str(row["Recommended Projects"]).split(","):
                        if project.strip():
                            st.write(f"🚀 {project.strip()}")

        else:
            st.info("No analytics available yet. Save recommendations to view analytics.")