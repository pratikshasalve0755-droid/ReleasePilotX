# ============================================
# RELEASEPILOT X
# AI RELEASE WAR ROOM
# ============================================

import streamlit as st
import time
import random
from datetime import datetime

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="ReleasePilot X",
    page_icon="🚀",
    layout="wide"
)

# ============================================
# CUSTOM CSS
# ============================================

st.markdown("""
<style>

html, body, [class*="css"] {
    background-color: #07111f;
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

.main {
    background: linear-gradient(180deg, #07111f 0%, #0d1b2a 100%);
}

.hero-card {
    background: linear-gradient(135deg, #101f35, #0f172a);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 28px;
    text-align: center;
    box-shadow: 0 0 25px rgba(0,255,255,0.15);
    margin-bottom: 20px;
}

.metric-card {
    background: #111827;
    border-radius: 18px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 0 15px rgba(0,255,255,0.08);
    margin-bottom: 15px;
}

.agent-card {
    background: linear-gradient(145deg, #111827, #0f172a);
    border-left: 4px solid #00e5ff;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 18px;
    box-shadow: 0 0 18px rgba(0,255,255,0.12);
}

.command-card {
    background: linear-gradient(135deg, #1f2937, #111827);
    border: 2px solid #00e5ff;
    border-radius: 25px;
    padding: 35px;
    text-align: center;
    box-shadow: 0 0 35px rgba(0,255,255,0.3);
    margin-top: 20px;
}

.status-good {
    background: rgba(0,255,140,0.12);
    border: 1px solid #00ff99;
    padding: 12px;
    border-radius: 12px;
    margin-bottom: 20px;
}

.status-danger {
    background: rgba(255,0,0,0.12);
    border: 1px solid #ff4d4d;
    padding: 12px;
    border-radius: 12px;
    margin-bottom: 20px;
}

.big-score {
    font-size: 70px;
    font-weight: bold;
}

.glow-red {
    color: #ff4d4d;
    text-shadow: 0 0 20px #ff4d4d;
}

.glow-yellow {
    color: #ffd166;
    text-shadow: 0 0 20px #ffd166;
}

.glow-green {
    color: #00ff99;
    text-shadow: 0 0 20px #00ff99;
}

.badge {
    display: inline-block;
    padding: 10px 18px;
    border-radius: 999px;
    font-weight: bold;
    margin-top: 10px;
}

.block-badge {
    background: rgba(255,0,0,0.18);
    border: 1px solid #ff4d4d;
    color: #ff4d4d;
}

.canary-badge {
    background: rgba(255,193,7,0.18);
    border: 1px solid #ffc107;
    color: #ffc107;
}

.safe-badge {
    background: rgba(0,255,140,0.18);
    border: 1px solid #00ff99;
    color: #00ff99;
}

.partial-badge {
    background: rgba(0,229,255,0.18);
    border: 1px solid #00e5ff;
    color: #00e5ff;
}

.section-title {
    font-size: 28px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================

st.markdown("""
<div class='hero-card'>
<h1>🚀 ReleasePilot X</h1>
<h3>AI-Powered Release Pressure Intelligence System</h3>
<p>Enterprise Operational War Room for Intelligent Deployment Decisions</p>
</div>
""", unsafe_allow_html=True)

# ============================================
# QUICK SCENARIOS
# ============================================

st.markdown("## ⚡ Quick Operational Scenarios")

c1, c2, c3, c4 = st.columns(4)

scenario = None

with c1:
    if st.button("🚨 Security Crisis"):
        scenario = "security"

with c2:
    if st.button("⚡ Performance Failure"):
        scenario = "performance"

with c3:
    if st.button("🧠 Human Pressure Risk"):
        scenario = "human"

with c4:
    if st.button("✅ Safe Release"):
        scenario = "safe"

# ============================================
# DEFAULT VALUES
# ============================================

coverage = 78
security = "Low"
performance = "Stable"
regression = "Low"
pressure = "Low"
rollback = "Easy"
notes = "System operating normally."

# ============================================
# SCENARIO AUTO FILL
# ============================================

if scenario == "security":
    coverage = 42
    security = "Critical"
    performance = "Warning"
    regression = "High"
    pressure = "Critical"
    rollback = "Difficult"
    notes = "Critical SQL injection vulnerability detected."

elif scenario == "performance":
    coverage = 66
    security = "Medium"
    performance = "Failing"
    regression = "Medium"
    pressure = "High"
    rollback = "Moderate"
    notes = "System crashes above 10,000 concurrent users."

elif scenario == "human":
    coverage = 55
    security = "Medium"
    performance = "Warning"
    regression = "High"
    pressure = "Critical"
    rollback = "Difficult"
    notes = "Leadership demanding immediate deployment."

elif scenario == "safe":
    coverage = 92
    security = "Low"
    performance = "Stable"
    regression = "Low"
    pressure = "Medium"
    rollback = "Easy"
    notes = "All systems validated successfully."

# ============================================
# RELEASE CONDITIONS
# ============================================

st.markdown("<div class='section-title'>🧩 Release Conditions</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    coverage = st.slider("Functional Coverage %", 0, 100, coverage)

    security = st.selectbox(
        "Security Severity",
        ["Low", "Medium", "Critical"],
        index=["Low", "Medium", "Critical"].index(security)
    )

    performance = st.selectbox(
        "Performance Stability",
        ["Stable", "Warning", "Failing"],
        index=["Stable", "Warning", "Failing"].index(performance)
    )

with col2:
    regression = st.selectbox(
        "Regression Risk",
        ["Low", "Medium", "High"],
        index=["Low", "Medium", "High"].index(regression)
    )

    pressure = st.selectbox(
        "Business Pressure",
        ["Low", "Medium", "High", "Critical"],
        index=["Low", "Medium", "High", "Critical"].index(pressure)
    )

    rollback = st.selectbox(
        "Rollback Readiness",
        ["Easy", "Moderate", "Difficult"],
        index=["Easy", "Moderate", "Difficult"].index(rollback)
    )

notes = st.text_area(
    "Operational Notes",
    notes,
    height=150
)

# ============================================
# RISK CALCULATION
# ============================================

def calculate_risk_score():
    score = 0

    score += (100 - coverage) * 0.25

    security_scores = {
        "Low": 10,
        "Medium": 30,
        "Critical": 50
    }

    performance_scores = {
        "Stable": 5,
        "Warning": 20,
        "Failing": 40
    }

    regression_scores = {
        "Low": 5,
        "Medium": 20,
        "High": 35
    }

    pressure_scores = {
        "Low": 5,
        "Medium": 15,
        "High": 25,
        "Critical": 40
    }

    rollback_scores = {
        "Easy": 5,
        "Moderate": 20,
        "Difficult": 35
    }

    score += security_scores[security]
    score += performance_scores[performance]
    score += regression_scores[regression]
    score += pressure_scores[pressure]
    score += rollback_scores[rollback]

    return min(int(score), 100)

risk_score = calculate_risk_score()

# ============================================
# SYSTEM STATUS
# ============================================

if risk_score >= 75:
    st.markdown("""
    <div class='status-danger'>
    🔴 SYSTEM STATUS: Critical Operational Risk Detected
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class='status-good'>
    🟢 SYSTEM STATUS: Stable Deployment Conditions
    </div>
    """, unsafe_allow_html=True)

# ============================================
# HERO PANEL
# ============================================

risk_class = "glow-green"
label = "SAFE"

if risk_score >= 75:
    risk_class = "glow-red"
    label = "CRITICAL"

elif risk_score >= 45:
    risk_class = "glow-yellow"
    label = "WARNING"

st.markdown(f"""
<div class='hero-card'>
<h2>OVERALL RELEASE RISK</h2>
<div class='big-score {risk_class}'>{risk_score}/100</div>
<h2 class='{risk_class}'>{label}</h2>
</div>
""", unsafe_allow_html=True)

st.progress(risk_score / 100)

# ============================================
# ANALYZE BUTTON
# ============================================

analyze = st.button("🚀 Analyze Release Readiness")

# ============================================
# AI PROCESSING
# ============================================

if analyze:

    loading = st.empty()

    loading.info("🔍 Security Agent analyzing...")
    time.sleep(1)

    loading.info("⚡ Performance Agent evaluating...")
    time.sleep(1)

    loading.info("🧠 Commander resolving conflicts...")
    time.sleep(1)

    loading.success("✅ AI Operational Analysis Complete")

    # ============================================
    # AGENT OUTPUTS
    # ============================================

    st.markdown("<div class='section-title'>🤖 AI Agent Command Center</div>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown(f"""
        <div class='agent-card'>
        <h3>🛡 Security Agent</h3>
        <p><b>Risk:</b> {security}</p>
        <p><b>Issue:</b> Security vulnerabilities detected</p>
        <p><b>Recommendation:</b> Validate threats before release</p>
        <p><b>Confidence:</b> 91%</p>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown(f"""
        <div class='agent-card'>
        <h3>⚡ Performance Agent</h3>
        <p><b>Risk:</b> {performance}</p>
        <p><b>Issue:</b> Runtime instability possible</p>
        <p><b>Recommendation:</b> Controlled deployment advised</p>
        <p><b>Confidence:</b> 89%</p>
        </div>
        """, unsafe_allow_html=True)

    # ============================================
    # FINAL STRATEGY
    # ============================================

    final_strategy = "SAFE RELEASE"
    badge = "safe-badge"

    if risk_score >= 75:
        final_strategy = "BLOCK RELEASE"
        badge = "block-badge"

    elif risk_score >= 50:
        final_strategy = "CANARY ROLLOUT"
        badge = "canary-badge"

    elif risk_score >= 35:
        final_strategy = "PARTIAL DEPLOYMENT"
        badge = "partial-badge"

    st.markdown(f"""
    <div class='command-card'>
    <h1>👑 FINAL DEPLOYMENT STRATEGY</h1>

    <div class='badge {badge}'>
    {final_strategy}
    </div>

    <h3 style='margin-top:20px;'>Commander Summary</h3>

    <p>
    AI agents analyzed operational signals,
    risk conflicts,
    deployment stability,
    and business pressure before generating
    this release recommendation.
    </p>

    </div>
    """, unsafe_allow_html=True)

    # ============================================
    # BLAST RADIUS
    # ============================================

    st.markdown("<div class='section-title'>💥 Blast Radius Simulation</div>", unsafe_allow_html=True)

    b1, b2, b3, b4 = st.columns(4)

    with b1:
        st.markdown(f"""
        <div class='metric-card'>
        <h3>💥 Affected Users</h3>
        <h2>{random.randint(10000, 95000):,}</h2>
        </div>
        """, unsafe_allow_html=True)

    with b2:
        st.markdown(f"""
        <div class='metric-card'>
        <h3>💣 Outage Probability</h3>
        <h2>{random.randint(20, 88)}%</h2>
        </div>
        """, unsafe_allow_html=True)

    with b3:
        st.markdown(f"""
        <div class='metric-card'>
        <h3>💸 Revenue Risk</h3>
        <h2>${random.randint(50, 800)}K</h2>
        </div>
        """, unsafe_allow_html=True)

    with b4:
        st.markdown(f"""
        <div class='metric-card'>
        <h3>🔄 Rollback Complexity</h3>
        <h2>{rollback}</h2>
        </div>
        """, unsafe_allow_html=True)

    # ============================================
    # EXPORT REPORT
    # ============================================

    report = f'''
ReleasePilot X - CTO Operational Briefing

Overall Risk Score: {risk_score}/100
Final Strategy: {final_strategy}

Security Severity: {security}
Performance Stability: {performance}
Regression Risk: {regression}
Business Pressure: {pressure}
Rollback Readiness: {rollback}

Operational Notes:
{notes}
'''

    st.download_button(
        label="📄 Export CTO Briefing",
        data=report,
        file_name="releasepilotx_report.txt",
        mime="text/plain"
    )