import streamlit as st
import time
import textwrap
from core.mock_data import SCENARIOS
from core.engine import CricFlowEngine

# Page Configuration
st.set_page_config(
    page_title="CricFlow - Automated Referee",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def render_html(html_str: str):
    """
    Cleans leading whitespace from multiline strings to avoid markdown code escaping 
    and outputs HTML code to the Streamlit container framework.
    """
    dedented = textwrap.dedent(html_str).strip()
    cleaned_lines = [line.lstrip() for line in dedented.splitlines()]
    st.markdown("\n".join(cleaned_lines), unsafe_allow_html=True)

# Custom Injected Styles (Themes, Shimmers, Digit-Flips, and Sweeps)
render_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,300;0,400;0,700;0,900;1,700&family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap');

/* Global style configurations */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #EBF5EE !important;
    font-family: 'DM Sans', sans-serif !important;
    color: #0F263E !important;
}

/* 3D Digit Scoreboard Flip loading effect */
@keyframes scoreboardFlip {
    0% { transform: rotateX(-90deg); opacity: 0; }
    100% { transform: rotateX(0deg); opacity: 1; }
}
.scoreboard-flip {
    animation: scoreboardFlip 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    transform-origin: top;
}

/* Seam sweep horizontal linear slide overlay */
@keyframes seamSweep {
    0% { left: -100%; }
    50% { left: 0%; }
    100% { left: 100%; }
}
.seam-sweep-overlay {
    position: fixed;
    top: 0;
    bottom: 0;
    width: 100%;
    background: linear-gradient(to right, transparent, #EBF5EE 20%, #0F263E 50%, #EBF5EE 80%, transparent);
    z-index: 100001;
    animation: seamSweep 0.6s cubic-bezier(0.77, 0, 0.175, 1) forwards;
}
.seam-line {
    position: absolute;
    top: 0;
    bottom: 0;
    left: 50%;
    width: 4px;
    background: repeating-linear-gradient(0deg, #FF1744, #FF1744 10px, white 10px, white 20px);
    transform: translateX(-50%);
}

/* Card panels */
.cricflow-card {
    background: linear-gradient(145deg, #ffffff 0%, #fafbfc 100%) !important;
    border-radius: 20px !important;
    border: 1px solid rgba(226, 232, 240, 0.8) !important;
    box-shadow: 0 10px 25px -5px rgba(15, 38, 62, 0.04), 0 8px 10px -6px rgba(15, 38, 62, 0.02) !important;
    padding: 1.25rem !important;
    margin-bottom: 1rem !important;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
}
.cricflow-card:hover {
    box-shadow: 0 20px 30px -10px rgba(15, 38, 62, 0.07), 0 10px 15px -8px rgba(15, 38, 62, 0.04) !important;
    transform: translateY(-2px) !important;
}

.cricflow-title {
    font-family: 'Barlow Condensed', sans-serif;
    color: #0F263E;
    font-weight: bold;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* Membership pass shimmer */
@keyframes passShimmer {
    0% { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
.premium-pass {
    background: linear-gradient(135deg, #0F263E 0%, #1E3A5F 40%, #2A4E7A 50%, #1E3A5F 60%, #0F263E 100%) !important;
    background-size: 200% 100% !important;
    animation: passShimmer 6s infinite linear !important;
    border-radius: 20px !important;
    padding: 1.25rem !important;
    color: white !important;
    box-shadow: 0 12px 20px -3px rgba(15, 38, 62, 0.3) !important;
    position: relative !important;
    overflow: hidden !important;
}

/* Pulsing ball */
@keyframes ballPulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.12); filter: drop-shadow(0 0 10px rgba(15, 38, 62, 0.15)); }
}
.ball-pulse {
    animation: ballPulse 2s infinite ease-in-out !important;
    display: inline-block !important;
}

/* Scenario selectors */
.scenario-pill button {
    background-color: white !important;
    color: #0F263E !important;
    border: 2px solid rgba(226, 232, 240, 0.8) !important;
    border-radius: 9999px !important;
    font-weight: 700 !important;
    font-size: 0.72rem !important;
    padding: 0.6rem 1.25rem !important;
    transition: all 0.2s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    box-shadow: 0 2px 4px rgba(15, 38, 62, 0.02) !important;
    margin-bottom: 8px !important;
}
.scenario-pill button:hover {
    transform: scale(1.05) translateY(-1px) !important;
    background-color: #0F263E !important;
    color: white !important;
    border-color: #0F263E !important;
    box-shadow: 0 8px 16px -4px rgba(15, 38, 62, 0.15) !important;
}

.active-scenario-pill button {
    background-color: #0F263E !important;
    color: white !important;
    border: 2px solid #0F263E !important;
    border-radius: 9999px !important;
    font-weight: 700 !important;
    font-size: 0.72rem !important;
    padding: 0.6rem 1.25rem !important;
    box-shadow: 0 8px 20px -4px rgba(15, 38, 62, 0.3) !important;
    transform: scale(1.05) !important;
    margin-bottom: 8px !important;
}

/* Upgrade stadium pass action link */
div.upgrade-pass-container {
    margin-top: -10px;
    margin-bottom: 12px;
}
div.upgrade-pass-container button {
    background-color: transparent !important;
    border: none !important;
    color: #FFD600 !important;
    font-size: 0.75rem !important;
    font-weight: bold !important;
    padding: 0 !important;
    cursor: pointer !important;
    transition: color 0.2s ease !important;
}
div.upgrade-pass-container button:hover {
    color: #00E676 !important;
    transform: scale(1.02) !important;
}

/* Top Nav Tabs */
.nav-tab button {
    background-color: white !important;
    color: #0F263E !important;
    border: 1px solid rgba(226, 232, 240, 0.8) !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 0.75rem !important;
    padding: 0.5rem 1rem !important;
    box-shadow: 0 2px 4px rgba(15, 38, 62, 0.02) !important;
    transition: all 0.2s ease !important;
}
.nav-tab button:hover {
    transform: scale(1.03) !important;
    background-color: rgba(15, 38, 62, 0.05) !important;
}
.active-nav-tab button {
    background-color: #0F263E !important;
    color: white !important;
    border: 1px solid #0F263E !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 0.75rem !important;
    padding: 0.5rem 1rem !important;
    box-shadow: 0 4px 10px rgba(15, 38, 62, 0.15) !important;
}

/* Lock premium buttons */
div.lock-cta button {
    background-color: #FFD600 !important;
    color: #0F263E !important;
    border-radius: 12px !important;
    font-size: 0.75rem !important;
    font-weight: bold !important;
    border: none !important;
    margin-top: -8px !important;
    margin-bottom: 12px !important;
}

/* Export CTA buttons */
div.save-actions button {
    background-color: white !important;
    color: #0F263E !important;
    border: 1.5px solid #0F263E !important;
    border-radius: 12px !important;
    font-size: 0.75rem !important;
    font-weight: bold !important;
    padding: 0.6rem !important;
    margin-top: 12px !important;
    transition: all 0.2s ease !important;
}
div.save-actions button:hover {
    transform: scale(1.05) !important;
    background-color: rgba(15, 38, 62, 0.05) !important;
}

div.export-actions button {
    background-color: #00E676 !important;
    color: #0F263E !important;
    border: 2px solid transparent !important;
    border-radius: 12px !important;
    font-size: 0.75rem !important;
    font-weight: 800 !important;
    padding: 0.7rem !important;
    margin-top: 6px !important;
    animation: border-pulse 2s infinite ease-in-out !important;
    transition: all 0.2s ease !important;
}
div.export-actions button:hover {
    transform: scale(1.05) !important;
    box-shadow: 0 0 12px rgba(0, 230, 118, 0.5) !important;
}

/* Ingest massive button */
div.analyze-btn button {
    background-color: #0F263E !important;
    color: white !important;
    border: 2px solid #0F263E !important;
    border-radius: 14px !important;
    font-family: 'Barlow Condensed', sans-serif !important;
    font-size: 1.1rem !important;
    font-weight: bold !important;
    letter-spacing: 0.05em !important;
    padding: 0.8rem !important;
    margin-top: 10px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 6px 20px rgba(15, 38, 62, 0.2) !important;
}
div.analyze-btn button:hover {
    transform: scale(1.05) !important;
    background-color: #1A3A5C !important;
    box-shadow: 0 10px 25px rgba(15, 38, 62, 0.35) !important;
}

/* Modals overlays styling */
.modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background-color: rgba(15, 38, 62, 0.7);
    backdrop-filter: blur(4px);
    z-index: 99998;
}
.modal-card {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    background-color: white;
    border: 2px solid #FFD600;
    border-radius: 20px;
    padding: 2rem;
    width: 90%;
    max-width: 440px;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
    z-index: 99999;
}

/* Checkouts buttons */
div.modal-checkout-pro button {
    background-color: #00E676 !important;
    color: #0F263E !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: bold !important;
    padding: 0.6rem !important;
    transition: all 0.2s ease !important;
}
div.modal-checkout-pro button:hover {
    transform: scale(1.05) !important;
}

div.modal-checkout-close button {
    background-color: transparent !important;
    color: #6B7A90 !important;
    border: none !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    transition: color 0.2s ease !important;
}
div.modal-checkout-close button:hover {
    color: #0F263E !important;
}

/* Floating Toasts */
.cricflow-toast {
    position: fixed;
    bottom: 24px;
    right: 24px;
    background-color: #0F263E;
    color: white;
    border: 1px solid rgba(203, 213, 225, 0.2);
    padding: 0.75rem 1.25rem;
    border-radius: 12px;
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    z-index: 100000;
    font-size: 0.85rem;
    font-weight: 600;
    animation: slideIn 0.3s ease-out;
}

@keyframes slideIn {
    from { transform: translateY(100px); opacity: 0; }
    to { transform: translateY(0); opacity: 1; }
}

@keyframes border-pulse {
    0%, 100% { border-color: rgba(0, 230, 118, 0.4); box-shadow: 0 0 0 0px rgba(0, 230, 118, 0.2); }
    50% { border-color: rgba(0, 230, 118, 1); box-shadow: 0 0 8px 2px rgba(0, 230, 118, 0.3); }
}

@keyframes pulse {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.1); opacity: 0.7; }
}

/* Streamlit defaults cleanups */
header {visibility: hidden;}
footer {visibility: hidden;}
#MainMenu {visibility: hidden;}

div.block-container {
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
    max-width: 100% !important;
    height: 100vh !important;
    overflow: hidden !important;
    display: flex !important;
    flex-direction: column !important;
}

div[data-testid="stHorizontalBlock"] {
    flex: 1 !important;
    min-height: 0 !important;
    gap: 1rem !important;
}

div[data-testid="stColumn"] {
    height: 100% !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    padding-right: 4px !important;
}

div[data-testid="stColumn"]::-webkit-scrollbar {
    width: 6px;
}
div[data-testid="stColumn"]::-webkit-scrollbar-track {
    background: transparent;
}
div[data-testid="stColumn"]::-webkit-scrollbar-thumb {
    background: #CBD5E1;
    border-radius: 4px;
}
div[data-testid="stColumn"]::-webkit-scrollbar-thumb:hover {
    background: #94A3B8;
}

/* Custom styled inputs for Dropzone */
div[data-testid="stFileUploader"] {
    margin-top: -12px !important;
    margin-bottom: 12px !important;
}
div[data-testid="stFileUploader"] section {
    padding: 0.4rem !important;
    background-color: white !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}
</style>
""")

# Session State Router Initialization
if "current_page" not in st.session_state:
    st.session_state.current_page = "home"
if "active_scenario" not in st.session_state:
    st.session_state.active_scenario = None
if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False
if "loading_step" not in st.session_state:
    st.session_state.loading_step = 0
if "show_modal" not in st.session_state:
    st.session_state.show_modal = False
if "toast_message" not in st.session_state:
    st.session_state.toast_message = ""
if "last_uploaded_file" not in st.session_state:
    st.session_state.last_uploaded_file = None
if "transition_active" not in st.session_state:
    st.session_state.transition_active = False

# SEAM-SWEEP TRANSITION HANDLER
if st.session_state.transition_active:
    render_html("""
    <div class="seam-sweep-overlay">
        <div class="seam-line"></div>
    </div>
    """)
    # Allow rendering overlay and trigger the animation
    time.sleep(0.5)
    st.session_state.transition_active = False
    st.rerun()

# Dynamic Scoreboard ticker widget context
scoreboard_html = """
<div style="display: flex; align-items: center; gap: 8px; font-family: 'Barlow Condensed', sans-serif;">
    <div style="background-color: #FF1744; color: white; padding: 2px 8px; border-radius: 6px; font-size: 0.7rem; font-weight: 900; animation: pulse 1s infinite;">LIVE</div>
    <div style="background-color: #0F263E; color: white; padding: 3px 12px; border-radius: 12px; font-size: 0.72rem; font-weight: bold; overflow: hidden; white-space: nowrap; max-width: 440px; display: inline-flex;">
        <marquee scrollamount="2.5" style="width: 280px;">🏏 IPL SCOREBOARD ticker: MI 174/4 (18.2) | Rohit 64*(32) | Bumrah 2/18 | Ashwin 1/24 (Target: 175)</marquee>
    </div>
</div>
"""

# Custom Header bar
st.markdown(f"""
<div style="
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: white;
    border: 1px solid rgba(226, 232, 240, 0.8);
    padding: 0.6rem 1.25rem;
    border-radius: 16px;
    box-shadow: 0 2px 8px -2px rgba(15, 38, 62, 0.03);
    margin-bottom: 0.75rem;
    z-index: 10;
">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div style="background-color: #0F263E; color: white; padding: 6px 12px; border-radius: 10px; font-weight: bold; font-size: 1.1rem; font-family: 'Barlow Condensed', sans-serif; letter-spacing: 0.05em;">CF</div>
        <div>
            <h1 class="cricflow-title" style="font-size: 1.1rem; margin: 0; line-height: 1;">CRICFLOW</h1>
            <p style="font-size: 0.6rem; color: #6B7A90; font-weight: bold; margin: 0;">The Intelligent AI Cricket Officiating Center</p>
        </div>
    </div>
    {scoreboard_html}
</div>
""", unsafe_allow_html=True)

# Top navigation menu tabs
nav_col1, nav_col2, nav_col3, nav_col4 = st.columns(4)
with nav_col1:
    is_active = st.session_state.current_page == "home"
    st.markdown(f'<div class="{"active-nav-tab" if is_active else "nav-tab"}">', unsafe_allow_html=True)
    if st.button("🏠 Ingest Center", key="tab_home", use_container_width=True):
        st.session_state.current_page = "home"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with nav_col2:
    is_active = st.session_state.current_page == "analysis"
    st.markdown(f'<div class="{"active-nav-tab" if is_active else "nav-tab"}">', unsafe_allow_html=True)
    if st.button("📊 Live Analysis", key="tab_analysis", use_container_width=True):
        if not st.session_state.active_scenario:
            st.session_state.toast_message = "⚠️ No analysis scenario selected yet!"
            st.rerun()
        else:
            st.session_state.current_page = "analysis"
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with nav_col3:
    is_active = st.session_state.current_page == "report"
    st.markdown(f'<div class="{"active-nav-tab" if is_active else "nav-tab"}">', unsafe_allow_html=True)
    if st.button("📄 Match Report", key="tab_report", use_container_width=True):
        if not st.session_state.active_scenario or not st.session_state.analysis_complete:
            st.session_state.toast_message = "⚠️ Perform officiating analysis first to compile the report!"
            st.rerun()
        else:
            st.session_state.current_page = "report"
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with nav_col4:
    is_active = st.session_state.current_page == "subscription"
    st.markdown(f'<div class="{"active-nav-tab" if is_active else "nav-tab"}">', unsafe_allow_html=True)
    if st.button("⚡ Subscription Matrix", key="tab_sub", use_container_width=True):
        st.session_state.current_page = "subscription"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# Spacing
st.markdown('<div style="margin-bottom: 0.75rem;"></div>', unsafe_allow_html=True)


# ---------------- PAGE CONTROLLER ROUTING ----------------

# 1. THE HOMEPAGE SECTION
if st.session_state.current_page == "home":
    col_left, col_right = st.columns([40, 60])
    
    with col_left:
        # Pass Pass card with premium shimmer
        st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
        render_html("""
        <div class="premium-pass">
            <div style="position: absolute; top: -20px; right: -20px; width: 60px; height: 60px; background-color: rgba(255, 255, 255, 0.05); border-radius: 50%; pointer-events: none;"></div>
            <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 0.5rem;">
                <span style="font-family: 'Barlow Condensed', sans-serif; font-size: 0.7rem; font-weight: bold; color: rgba(255,255,255,0.6); letter-spacing: 0.05em;">🏟️ MY STADIUM PASS</span>
                <span style="background-color: rgba(255,255,255,0.15); font-size: 0.6rem; font-weight: bold; padding: 1px 5px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.25);">FREE TIER</span>
            </div>
            <h3 style="font-size: 0.85rem; font-weight: bold; margin-bottom: 0.5rem; letter-spacing: 0.02em; font-family: 'DM Sans', sans-serif;">RAKESH NAIR</h3>
            
            <div style="margin-top: 0.75rem;">
                <div style="display: flex; gap: 4px; margin-bottom: 4px;">
                    <div style="height: 5px; flex: 1; background-color: #00E676; border-radius: 2px;"></div>
                    <div style="height: 5px; flex: 1; background-color: #00E676; border-radius: 2px;"></div>
                    <div style="height: 5px; flex: 1; background-color: #00E676; border-radius: 2px;"></div>
                    <div style="height: 5px; flex: 1; background-color: rgba(255,255,255,0.2); border-radius: 2px;"></div>
                    <div style="height: 5px; flex: 1; background-color: rgba(255,255,255,0.2); border-radius: 2px;"></div>
                </div>
                <div style="display: flex; justify-content: space-between; font-size: 0.6rem; font-weight: 600; color: rgba(255,255,255,0.7); font-family: 'DM Sans', sans-serif;">
                    <span>3 of 5 daily scans remaining</span>
                    <span>60% Limit</span>
                </div>
            </div>
        </div>
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="upgrade-pass-container">', unsafe_allow_html=True)
        if st.button("⚡ Upgrade to Unlimited Stadium scans →", key="btn_upgrade_pass_home"):
            st.session_state.current_page = "subscription"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

        # Scenario selection presets
        render_html("""
        <div class="cricflow-card">
            <span class="cricflow-title" style="font-size: 0.75rem; display: block; margin-bottom: 8px;">Target Officiating Presets</span>
            <p style="font-size: 0.68rem; color: #6B7A90; margin-top: -6px; margin-bottom: 12px;">Select a preset scenario below to load match data parameters:</p>
        </div>
        """)
        
        for sid, scen in SCENARIOS.items():
            is_active = st.session_state.active_scenario == sid
            wrapper_class = "active-scenario-pill" if is_active else "scenario-pill"
            
            st.markdown(f'<div class="{wrapper_class}">', unsafe_allow_html=True)
            if st.button(f"{'🎯' if sid == 'caught_behind' else '🦵' if sid == 'lbw' else '☀️'} {scen['title']}", key=f"btn_home_{sid}", use_container_width=True):
                st.session_state.active_scenario = sid
                st.session_state.analysis_complete = False
                st.session_state.loading_step = 0
                st.session_state.toast_message = f"💡 Preset loaded: {scen['title']}"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
    with col_right:
        st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
        # Media Ingest Hub
        render_html("""
        <div class="cricflow-card" style="border: 2px dashed #0F263E; text-align: center; padding: 2rem 1rem; margin-bottom: 8px;">
            <div class="ball-pulse" style="font-size: 2.2rem; margin-bottom: 0.4rem;">🏏</div>
            <p class="cricflow-title" style="font-size: 0.85rem; margin-bottom: 4px;">Drag and Drop Match Clip</p>
            <p style="font-size: 0.68rem; color: #6B7A90; margin: 0;">Supports high-speed officiating replays in mp4, mov, avi format</p>
        </div>
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader(
            "Upload match clip file",
            type=["mp4", "mov", "avi"],
            label_visibility="collapsed",
            key="home_uploader"
        )
        
        if uploaded_file is not None:
            if st.session_state.last_uploaded_file != uploaded_file.name:
                st.session_state.last_uploaded_file = uploaded_file.name
                import random
                random_scenario = random.choice(list(SCENARIOS.keys()))
                st.session_state.active_scenario = random_scenario
                st.session_state.analysis_complete = False
                st.session_state.loading_step = 0
                st.session_state.toast_message = f"✅ Clip '{uploaded_file.name}' ingest complete! Ready to initiate scans."
                st.rerun()
                
        # Youtube URL field input
        st.markdown('<p class="cricflow-title" style="font-size: 0.72rem; margin-top: 10px; margin-bottom: 4px; color:#6B7A90;">YouTube Stream URL</p>', unsafe_allow_html=True)
        yt_input = st.text_input(
            "Enter YouTube Match URL",
            placeholder="https://www.youtube.com/watch?v=...",
            label_visibility="collapsed",
            key="home_yt_url"
        )
        
        if yt_input:
            if "last_yt_url" not in st.session_state or st.session_state.last_yt_url != yt_input:
                st.session_state.last_yt_url = yt_input
                import random
                st.session_state.active_scenario = random.choice(list(SCENARIOS.keys()))
                st.session_state.analysis_complete = False
                st.session_state.loading_step = 0
                st.session_state.toast_message = "✅ YouTube Live feed hook succeeded! Ready to scan."
                st.rerun()
        
        # Massive Analyze Button
        st.markdown('<div class="analyze-btn">', unsafe_allow_html=True)
        if st.button("🚀 INITIATE MULTI-MODAL DECISION REVIEW", key="btn_home_analyze", use_container_width=True):
            if not st.session_state.active_scenario:
                st.session_state.toast_message = "⚠️ Please select a target scenario preset first!"
                st.rerun()
            else:
                st.session_state.transition_active = True
                st.session_state.current_page = "analysis"
                st.session_state.analysis_complete = False
                st.session_state.loading_step = 0
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# 2. THE ANALYSIS SCREEN SECTION (Standard Cockpit Layout)
elif st.session_state.current_page == "analysis":
    # Grid Layout Columns [25%, 45%, 30%]
    col_a1, col_a2, col_a3 = st.columns([25, 45, 30])
    
    # Zone 1 (Left 25%): AI Officiating Logs
    with col_a1:
        st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
        # Check if loaded sequence runs
        if not st.session_state.analysis_complete:
            log_placeholder = st.empty()
            steps_text = [
                "👀 Scanning the scoreboard... got it!",
                "🎧 Listening to the stump microphones...",
                "📐 Calculating the ball's flight path...",
                "✅ Analysis locked. Rendering verdict..."
            ]
            for step in range(1, 5):
                st.session_state.loading_step = step
                with log_placeholder.container():
                    progress_pct = step * 25
                    steps_html = ""
                    for idx, text in enumerate(steps_text):
                        is_done = step > idx
                        is_current = step == idx + 1
                        
                        if is_done:
                            bullet_style = "background-color: #00E676; border-color: #00E676; color: #0F263E;"
                            bullet_text = "✓"
                            opacity = "opacity: 1; color: #0F263E;"
                        elif is_current:
                            bullet_style = "background-color: #FFD600; border-color: #0F263E; color: #0F263E; animation: pulse 1s infinite;"
                            bullet_text = ""
                            opacity = "opacity: 1; color: #0F263E;"
                        else:
                            bullet_style = "background-color: white; border-color: #CBD5E1; color: transparent;"
                            bullet_text = ""
                            opacity = "opacity: 0.3; color: #6B7A90;"
                        
                        steps_html += f"""
                        <div style="position: relative; padding-left: 20px; margin-bottom: 0.5rem; font-size: 0.7rem;">
                            <span style="
                                position: absolute; left: 0; top: 1px;
                                width: 12px; height: 12px; border-radius: 50%;
                                display: flex; align-items: center; justify-content: center;
                                font-size: 7px; font-weight: bold; border: 1px solid #CBD5E1;
                                {bullet_style}
                            ">{bullet_text}</span>
                            <p style="font-weight: 600; margin: 0; {opacity}">{text}</p>
                        </div>
                        """
                    render_html(f"""
                    <div class="cricflow-card">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                            <span class="cricflow-title" style="font-size: 0.72rem;">AI Officiating Log</span>
                            <span style="font-size: 0.65rem; font-weight: bold; background-color: #E2EFE5; padding: 1px 5px; border-radius: 4px;">{progress_pct}%</span>
                        </div>
                        <div style="background-color: #E2EFE5; height: 5px; border-radius: 3px; overflow: hidden; margin-bottom: 8px;">
                            <div style="background-color: #0F263E; width: {progress_pct}%; height: 100%; transition: width 0.3s ease;"></div>
                        </div>
                        <div style="border-left: 2px solid #D2E7D7; margin-left: 5px; padding-top: 2px;">
                            {steps_html}
                        </div>
                    </div>
                    """)
                time.sleep(0.6)
            st.session_state.analysis_complete = True
            st.rerun()
            
        else:
            # Render Static locked log
            steps_text = [
                "👀 Scanning the scoreboard... got it!",
                "🎧 Listening to the stump microphones...",
                "📐 Calculating the ball's flight path...",
                "✅ Analysis locked. Rendering verdict..."
            ]
            steps_html = ""
            for text in steps_text:
                steps_html += f"""
                <div style="position: relative; padding-left: 20px; margin-bottom: 0.5rem; font-size: 0.7rem;">
                    <span style="
                        position: absolute; left: 0; top: 1px;
                        width: 12px; height: 12px; border-radius: 50%;
                        display: flex; align-items: center; justify-content: center;
                        font-size: 7px; font-weight: bold; border: 1px solid #CBD5E1;
                        background-color: #00E676; border-color: #00E676; color: #0F263E;
                    ">✓</span>
                    <p style="font-weight: 600; margin: 0; opacity: 1; color: #0F263E;">{text}</p>
                </div>
                """
            render_html(f"""
            <div class="cricflow-card">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                    <span class="cricflow-title" style="font-size: 0.72rem;">AI Officiating Log</span>
                    <span style="font-size: 0.65rem; font-weight: bold; background-color: #E2EFE5; padding: 1px 5px; border-radius: 4px;">LOCKED</span>
                </div>
                <div style="background-color: #E2EFE5; height: 5px; border-radius: 3px; overflow: hidden; margin-bottom: 8px;">
                    <div style="background-color: #0F263E; width: 100%; height: 100%;"></div>
                </div>
                <div style="border-left: 2px solid #D2E7D7; margin-left: 5px; padding-top: 2px;">
                    {steps_html}
                </div>
            </div>
            """)
        st.markdown('</div>', unsafe_allow_html=True)
            
    # Zone 2 (Center 45%): Dynamic Multi-Modal Evidence
    with col_a2:
        st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
        if st.session_state.analysis_complete:
            scenario_data = SCENARIOS[st.session_state.active_scenario]
            ocr_parts = scenario_data["ocr_state"].split(" | ")
            over_txt = ocr_parts[0]
            players_txt = ocr_parts[1].split(" to ")
            bowler_name = players_txt[0]
            batsman_name = players_txt[1]
            
            # Panel 1 — Match Snapshot (OCR Data)
            st.markdown('<p class="cricflow-title" style="font-size: 0.7rem; margin-bottom: 6px; color:#6B7A90;">Match Snapshot (OCR Data Lock)</p>', unsafe_allow_html=True)
            snap_col1, snap_col2 = st.columns(2)
            with snap_col1:
                render_html(f"""
                <div style="background-color: rgba(15,38,62,0.03); border: 1px solid rgba(15,38,62,0.06); padding: 8px 12px; border-radius: 12px; display: flex; align-items: center; gap: 8px;">
                    <span style="font-size: 1.4rem;">🎳</span>
                    <div>
                        <span style="font-size: 0.55rem; color:#6B7A90; font-weight: bold; text-transform: uppercase;">Bowler</span>
                        <h5 style="font-size: 0.72rem; font-weight: bold; margin: 0; color: #0F263E;">{bowler_name}</h5>
                        <span style="font-size: 0.6rem; color: #6B7A90; font-weight: 600;">{over_txt}</span>
                    </div>
                </div>
                """)
            with snap_col2:
                render_html(f"""
                <div style="background-color: rgba(15,38,62,0.03); border: 1px solid rgba(15,38,62,0.06); padding: 8px 12px; border-radius: 12px; display: flex; align-items: center; gap: 8px;">
                    <span style="font-size: 1.4rem;">🏏</span>
                    <div>
                        <span style="font-size: 0.55rem; color:#6B7A90; font-weight: bold; text-transform: uppercase;">Batsman</span>
                        <h5 style="font-size: 0.72rem; font-weight: bold; margin: 0; color: #0F263E;">{batsman_name}</h5>
                        <span style="font-size: 0.6rem; color: #00E676; font-weight: bold;">On Strike</span>
                    </div>
                </div>
                """)

            # Panel 2 — Acoustic Detector
            st.markdown('<p class="cricflow-title" style="font-size: 0.7rem; margin-top: 10px; margin-bottom: 4px; color:#6B7A90;">🎧 Stump Microphone Analysis</p>', unsafe_allow_html=True)
            render_html(CricFlowEngine.get_acoustic_wave(scenario_data["audio_data_type"]))
            render_html(f"""
            <div style="background-color: rgba(15,38,62,0.02); border: 1px solid rgba(15,38,62,0.06); border-radius: 12px; padding: 6px 10px; font-size: 0.7rem; font-weight: 500; margin-top: 4px; line-height: 1.35; color: #0F263E;">
                {scenario_data["audio_desc"]}
            </div>
            """)

            # Panel 3 — Geometric Path
            st.markdown('<p class="cricflow-title" style="font-size: 0.7rem; margin-top: 10px; margin-bottom: 4px; color:#6B7A90;">📐 Ball Trajectory & Vector Analysis</p>', unsafe_allow_html=True)
            render_html(CricFlowEngine.get_geometric_path(scenario_data["capture_type"]))
            render_html(f"""
            <div style="background-color: rgba(15,38,62,0.02); border: 1px solid rgba(15,38,62,0.06); border-radius: 12px; padding: 6px 10px; font-size: 0.7rem; font-weight: 500; margin-top: 4px; line-height: 1.35; color: #0F263E;">
                {scenario_data["visual_desc"]}
            </div>
            """)

            # Panel 4 — Premium Analytics Lock
            render_html("""
            <div class="cricflow-card" style="border: 2px solid #FFD600; position: relative; overflow: hidden; margin-top: 10px; padding: 1rem 1.25rem 0.5rem 1.25rem;">
                <div style="background-color: #FFD600; position: absolute; top: 0; left: 0; right: 0; height: 4px;"></div>
                <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.4rem;">
                    <span style="color: #FFD600; font-size: 0.9rem;">🔒</span>
                    <span class="cricflow-title" style="font-size: 0.75rem;">Advanced Pitch & Spin Analytics</span>
                </div>
                <div style="filter: blur(3px); opacity: 0.5; font-size: 0.65rem; color: #6B7A90; line-height: 1.3; pointer-events: none; user-select: none;">
                    🏏 Spin Axis Rotation: 242.4 rad/s | Drift Vector: +2.4°<br>
                    📈 Degradation Heatmap: Wear point at 1.4m from batting crease<br>
                    📐 Seam Deviation: 1.1° post-bounce lateral deviation (Seam Position: 12-o-clock)
                </div>
                <div style="margin-top: 0.5rem; margin-bottom: 0.5rem;">
                    <p style="font-size: 0.62rem; color: #6B7A90; margin: 0 0 6px 0;">Unlock tracking degradation heatmaps, drift vectors & seam positions</p>
                </div>
            </div>
            """)
            st.markdown('<div class="lock-cta">', unsafe_allow_html=True)
            if st.button("🌟 Unlock Pro Analytics — ₹499/mo", key="btn_unlock_analytics_page"):
                st.session_state.show_modal = True
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="text-align: center; padding: 3rem 0;">
                    <p style="color:#6B7A90; font-weight:bold; font-size:0.8rem;">Loading evidence boards...</p>
                </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Zone 3 (Right 30%): Official Verdict Banner & Moment of Truth
    with col_a3:
        st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
        if st.session_state.analysis_complete:
            # 3A. Stadium Flash Banner
            if scenario_data["decision"] == "OUT":
                render_html("""
                <div style="background-color: #FF1744; color: white; padding: 12px 16px; border-radius: 12px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); margin-bottom: 8px; position: relative; overflow: hidden;">
                    <div style="position: absolute; top: 0; right: 0; width: 60px; height: 100%; background-color: rgba(0,0,0,0.05); transform: skewX(12deg); pointer-events: none;"></div>
                    <span style="font-family: 'Barlow Condensed', sans-serif; font-size: 0.7rem; font-weight: bold; color: rgba(255,255,255,0.8); letter-spacing: 0.05em;">🚨 OFFICIAL DECISION</span>
                    <h2 style="font-family: 'Barlow Condensed', sans-serif; font-size: 1.6rem; font-weight: 900; margin: 0; letter-spacing: 0.05em; line-height: 1.1;">OUT</h2>
                    <p style="font-size: 0.6rem; font-weight: bold; text-transform: uppercase; color: rgba(255,255,255,0.95); margin-top: 1px; margin-bottom: 0;">WICKET CONFIRMED</p>
                </div>
                """)
            else:
                render_html("""
                <div style="background-color: #00E676; color: #0F263E; padding: 12px 16px; border-radius: 12px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); margin-bottom: 8px; position: relative; overflow: hidden;">
                    <div style="position: absolute; top: 0; right: 0; width: 60px; height: 100%; background-color: rgba(255,255,255,0.15); transform: skewX(12deg); pointer-events: none;"></div>
                    <span style="font-family: 'Barlow Condensed', sans-serif; font-size: 0.7rem; font-weight: bold; color: rgba(15,38,62,0.8); letter-spacing: 0.05em;">🎉 OFFICIAL DECISION</span>
                    <h2 style="font-family: 'Barlow Condensed', sans-serif; font-size: 1.6rem; font-weight: 900; margin: 0; letter-spacing: 0.05em; line-height: 1.1;">NOT OUT</h2>
                    <p style="font-size: 0.6rem; font-weight: bold; text-transform: uppercase; color: #0F263E; margin-top: 1px; margin-bottom: 0;">EXCELLENT REVIEW!</p>
                </div>
                """)

            # Verdict text
            render_html(f"""
            <div class="cricflow-card" style="margin-top: -2px; padding: 12px; margin-bottom: 8px;">
                <p style="font-size: 0.72rem; font-weight: bold; margin-bottom: 3px; color: #0F263E; line-height: 1.3;">{scenario_data["chat_msg"]}</p>
                <p style="font-size: 0.65rem; color: #6B7A90; font-weight: 600; margin: 0;">{scenario_data["time_desc"]}</p>
            </div>
            """)

            # 3B. Moment of Truth Frame
            st.markdown(f'<p class="cricflow-title" style="font-size: 0.7rem; margin-bottom: 4px; color:#6B7A90;">🎬 Decision Frame Lock</p>', unsafe_allow_html=True)
            render_html(CricFlowEngine.get_moment_of_truth_frame(scenario_data["capture_type"]))

            # 3C. Export options
            st.markdown('<div class="save-actions">', unsafe_allow_html=True)
            if st.button("💾 Save Decision Capture (Free)", key="btn_save_free_page"):
                st.session_state.toast_message = "✅ Saved! (Low-res preview downloaded)"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="export-actions">', unsafe_allow_html=True)
            if st.button("🎬 Export Broadcast-Ready 4K Clip (Pro)", key="btn_export_pro_page"):
                st.session_state.show_modal = True
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="text-align: center; padding: 3rem 0;">
                    <p style="color:#6B7A90; font-weight:bold; font-size:0.8rem;">Loading verdicts...</p>
                </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


# 3. THE MATCH REPORT PORTAL SECTION
elif st.session_state.current_page == "report":
    st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
    scenario_data = SCENARIOS[st.session_state.active_scenario]
    
    col_rep_left, col_rep_right = st.columns([60, 40])
    
    with col_rep_left:
        render_html(f"""
        <div class="cricflow-card">
            <h2 class="cricflow-title" style="font-size: 1.4rem; margin-bottom: 4px;">OFFICIAL REFEREE DOCKET</h2>
            <p style="font-size: 0.75rem; color:#6B7A90; font-weight:bold; margin-bottom: 15px;">MATCH OFFICIATING SYSTEM CALIBRATION FEEDBACK</p>
            
            <div style="background-color: {'#FF1744' if scenario_data["decision"] == 'OUT' else '#00E676'}; color: {'white' if scenario_data["decision"] == 'OUT' else '#0F263E'}; padding: 10px 16px; border-radius: 8px; font-weight: bold; font-size: 0.95rem; margin-bottom: 15px; font-family: 'Barlow Condensed', sans-serif; letter-spacing: 0.05em;">
                OFFICIAL VERDICT: {scenario_data["decision"]} (AI-LOCKED)
            </div>
            
            <table style="width:100%; border-collapse: collapse; font-size:0.75rem; color:#0F263E;">
                <tr style="border-bottom: 1px solid #E2E8F0;"><td style="font-weight:bold; padding:8px 0; color:#6B7A90; width:150px;">Scenario Key</td><td>{scenario_data["id"]}</td></tr>
                <tr style="border-bottom: 1px solid #E2E8F0;"><td style="font-weight:bold; padding:8px 0; color:#6B7A90;">Match State</td><td>{scenario_data["ocr_state"]}</td></tr>
                <tr style="border-bottom: 1px solid #E2E8F0;"><td style="font-weight:bold; padding:8px 0; color:#6B7A90;">Acoustic Audio</td><td>{scenario_data["audio_desc"]}</td></tr>
                <tr style="border-bottom: 1px solid #E2E8F0;"><td style="font-weight:bold; padding:8px 0; color:#6B7A90;">Geometric Visual</td><td>{scenario_data["visual_desc"]}</td></tr>
                <tr style="border-bottom: 1px solid #E2E8F0;"><td style="font-weight:bold; padding:8px 0; color:#6B7A90;">Temporal Wave</td><td>{scenario_data["time_desc"]}</td></tr>
                <tr style="border-bottom: 1px solid #E2E8F0;"><td style="font-weight:bold; padding:8px 0; color:#6B7A90;">Referee Remarks</td><td>{scenario_data["chat_msg"]}</td></tr>
            </table>
        </div>
        """)
        
    with col_rep_right:
        render_html("""
        <div class="cricflow-card">
            <h3 class="cricflow-title" style="font-size: 0.9rem; margin-bottom: 8px;">Governance Document Exports</h3>
            <p style="font-size: 0.72rem; color:#6B7A90; margin-bottom: 15px;">Compile and export this official officiating telemetry log block into a physical format sheet for board submission.</p>
        </div>
        """)
        
        # Compile ReportLab PDF document
        pdf_report_bytes = CricFlowEngine.generate_pdf_report(scenario_data)
        st.download_button(
            label="📥 Download Official PDF Report",
            data=pdf_report_bytes,
            file_name=f"cricflow_report_{scenario_data['id']}.pdf",
            mime="application/pdf",
            key="btn_dl_pdf",
            use_container_width=True
        )
        
        # Compile HTML print sheet fallback
        html_report_str = CricFlowEngine.generate_html_report(scenario_data)
        st.download_button(
            label="📄 Download HTML Docket Sheet",
            data=html_report_str,
            file_name=f"cricflow_report_{scenario_data['id']}.html",
            mime="text/html",
            key="btn_dl_html",
            use_container_width=True
        )
    st.markdown('</div>', unsafe_allow_html=True)


# 4. THE SUBSCRIPTION CENTER SECTION
elif st.session_state.current_page == "subscription":
    st.markdown('<div class="scoreboard-flip">', unsafe_allow_html=True)
    
    st.markdown("""
        <div style="text-align: center; margin-bottom: 1.5rem;">
            <h2 class="cricflow-title" style="font-size: 1.6rem; color:#0F263E; margin-bottom: 4px;">Choose Your CricFlow Tier</h2>
            <p style="font-size: 0.8rem; color:#6B7A90; font-weight: 500;">Unlock professional-grade televised review graphics and spin vectors</p>
        </div>
    """, unsafe_allow_html=True)
    
    col_sub_free, col_sub_pro = st.columns(2)
    
    with col_sub_free:
        render_html("""
        <div class="cricflow-card" style="min-height: 280px; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
                <span class="cricflow-title" style="font-size: 1rem; display: block; color:#6B7A90;">CricFlow Free</span>
                <h3 style="font-size: 1.6rem; font-weight: 900; margin: 8px 0; color:#0F263E;">₹0 <span style="font-size:0.8rem; color:#6B7A90; font-weight:normal;">/ month</span></h3>
                
                <div style="display: flex; flex-direction: column; gap: 8px; margin-top: 15px; font-size: 0.75rem; font-weight: 600; color:#0F263E;">
                    <div>✓ <span>5 daily automated officiating scans</span></div>
                    <div>✓ <span>Basic Snicko & Hawkeye visuals</span></div>
                    <div>✓ <span>Low-res screenshot dockets save</span></div>
                    <div style="opacity: 0.4;">✗ <span>No advanced spin & seam vectors</span></div>
                    <div style="opacity: 0.4;">✗ <span>No 4K broadcast-ready export</span></div>
                </div>
            </div>
            <div style="margin-top: 20px; text-align: center; font-size:0.75rem; font-weight:bold; color:#6B7A90; background-color:#E2EFE5; padding: 10px; border-radius: 10px;">
                ACTIVE TIER PASS
            </div>
        </div>
        """)
        
    with col_sub_pro:
        # Pro pricing card
        render_html("""
        <div class="cricflow-card" style="border: 2px solid #FFD600; min-height: 280px; display: flex; flex-direction: column; justify-content: space-between; position: relative;">
            <div style="background-color: #FFD600; height: 4px; position: absolute; top:0; left:0; right:0;"></div>
            <div>
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span class="cricflow-title" style="font-size: 1.05rem; display: block; color:#FFD600;">CricFlow Pro</span>
                    <span style="background-color: rgba(255, 214, 0, 0.2); border: 1px solid #FFD600; font-size:0.6rem; font-weight:bold; padding:2px 6px; border-radius:4px; color:#0F263E;">RECOMMENDED</span>
                </div>
                <h3 style="font-size: 1.6rem; font-weight: 900; margin: 8px 0; color:#0F263E;">₹499 <span style="font-size:0.8rem; color:#6B7A90; font-weight:normal;">/ month ($5.99 USD)</span></h3>
                
                <div style="display: flex; flex-direction: column; gap: 8px; margin-top: 15px; font-size: 0.75rem; font-weight: 600; color:#0F263E;">
                    <div>✓ <span>Unlimited automated match scans</span></div>
                    <div>✓ <span>Advanced seam, spin axis & drift heatmaps</span></div>
                    <div>✓ <span>Watermark-free 4K broadcast exports</span></div>
                    <div>✓ <span>Priority compute core indexing (0.1s latency)</span></div>
                    <div>✓ <span>Officiating PDF Governance report downloads</span></div>
                </div>
            </div>
        </div>
        """)
        
        # Streamlit button inside Pro tab
        if st.button("🚀 Upgrade to Pro Tier — ₹499/mo", key="btn_sub_checkout_pro", use_container_width=True):
            st.session_state.toast_message = "🚀 Pro Membership Activated! Welcome to CricFlow Pro."
            st.rerun()
            
    st.markdown('</div>', unsafe_allow_html=True)


# PRO UPGRADE MODAL - CENTER OVERLAY (For checkout triggers)
if st.session_state.show_modal:
    st.markdown('<div class="modal-backdrop"></div>', unsafe_allow_html=True)
    
    with st.container(border=False):
        st.markdown('<div class="modal-card">', unsafe_allow_html=True)
        
        render_html("""
        <div style="text-align: center; margin-bottom: 1.25rem;">
            <span style="font-size: 2.2rem; display: block; margin-bottom: 4px;">⚡</span>
            <h2 class="cricflow-title" style="font-size: 1.3rem; margin: 0 0 4px 0; color: #0F263E;">Upgrade to CricFlow Pro</h2>
            <div style="background-color: rgba(255, 214, 0, 0.15); color: #0F263E; border: 1px solid #FFD600; padding: 4px 12px; border-radius: 12px; display: inline-block; font-weight: bold; font-size: 0.85rem; margin-top: 6px;">
                ₹499 / month <span style="font-size: 0.72rem; color: #6B7A90;">($5.99 USD)</span>
            </div>
        </div>
        
        <div style="display: flex; flex-direction: column; gap: 0.6rem; margin-bottom: 1.5rem; font-size: 0.75rem; font-weight: 600; color: #0F263E;">
            <div style="display: flex; gap: 8px;"><span style="color:#00E676; font-weight:bold;">✓</span> <span>Unlimited automated match reviews</span></div>
            <div style="display: flex; gap: 8px;"><span style="color:#00E676; font-weight:bold;">✓</span> <span>Advanced spin & seam analytics (real-time)</span></div>
            <div style="display: flex; gap: 8px;"><span style="color:#00E676; font-weight:bold;">✓</span> <span>Watermark-free 4K broadcast exports</span></div>
            <div style="display: flex; gap: 8px;"><span style="color:#00E676; font-weight:bold;">✓</span> <span>Priority edge-compute processing</span></div>
            <div style="display: flex; gap: 8px;"><span style="color:#00E676; font-weight:bold;">✓</span> <span>Multi-match batch scanning</span></div>
        </div>
        """)
        
        m_col1, m_col2 = st.columns(2)
        with m_col1:
            st.markdown('<div class="modal-checkout-pro">', unsafe_allow_html=True)
            if st.button("🚀 Start Pro", key="modal_start_pro", use_container_width=True):
                st.session_state.show_modal = False
                st.session_state.toast_message = "🚀 Pro Membership Activated! Welcome to CricFlow Pro."
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
        with m_col2:
            st.markdown('<div class="modal-checkout-close">', unsafe_allow_html=True)
            if st.button("Maybe later", key="modal_close", use_container_width=True):
                st.session_state.show_modal = False
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
                
        st.markdown('</div>', unsafe_allow_html=True)


# FLOATING TOAST NOTIFICATION
if st.session_state.toast_message:
    render_html(f"""
    <div class="cricflow-toast">
        <span>{st.session_state.toast_message}</span>
    </div>
    """)
    st.session_state.toast_message = ""
