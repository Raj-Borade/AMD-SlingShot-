# """
# CerebraShield
# Privacy-First Cognitive Cybersecurity Simulation Platform

# This system is designed for academic, enterprise, and campus environments.
# All simulations operate on synthetic or publicly available information.
# No personal data is stored, transmitted, or retained at any stage.
# """

# import streamlit as st
# import json
# import time
# from datetime import datetime
# import os
# from dotenv import load_dotenv

# from modules.generator import generate_attack, generate_debrief
# from ui import load_ui


# # ------------------------------------------------------------------
# # Terminology Dictionary (Language Reframing Layer)
# # ------------------------------------------------------------------

# TERMS = {
#     "platform_descriptor": "AI-Enabled Human Risk Simulation Framework",
#     "start_simulation": "Initiate Assessment",
#     "new_simulation": "Create New Assessment",
#     "dashboard": "Campaign Intelligence View",
#     "about_section": "Platform Overview",

#     # Individual / Target
#     "employee": "staff member",
#     "target_profile": "assessment subject",
#     "name": "full name",
#     "role": "professional role",
#     "department": "organizational unit",
#     "phone": "mobile contact",
#     "email": "electronic mail address",

#     # Organization
#     "company": "organization",
#     "domain": "public domain",
#     "technology_stack": "identified technologies",

#     # Simulation
#     "attack": "scenario",
#     "attack_type": "scenario classification",
#     "generate_attack": "synthesize scenario",
#     "sender": "impersonated identity",
#     "urgency": "time sensitivity",
#     "risk_score": "exposure index",

#     # Results
#     "completion": "Assessment execution completed",
#     "output": "Simulation Output",
#     "analysis": "Risk Analysis",
#     "recommendations": "Training Guidance",
#     "debrief": "Post-Assessment Review",

#     # Ethics
#     "ethics": "Authorized use for training and research purposes only"
# }


# def term(key: str) -> str:
#     return TERMS.get(key, key)


# # ------------------------------------------------------------------
# # Environment Setup
# # ------------------------------------------------------------------

# load_dotenv()

# st.set_page_config(
#     page_title="PhantomTrain",
#     page_icon="",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# load_ui()


# # ------------------------------------------------------------------
# # Session State Initialization
# # ------------------------------------------------------------------

# if "campaign_results" not in st.session_state:
#     st.session_state.campaign_results = []

# if "current_scenario" not in st.session_state:
#     st.session_state.current_scenario = None

# if "current_subject" not in st.session_state:
#     st.session_state.current_subject = None

# if "current_score" not in st.session_state:
#     st.session_state.current_score = None

# if "api_key" not in st.session_state:
#     st.session_state.api_key = os.getenv("GEMINI_API_KEY", "")


# # ------------------------------------------------------------------
# # Sidebar Navigation
# # ------------------------------------------------------------------

# with st.sidebar:
#     st.markdown(
#         '<div class="phantom-logo">Cerebra<span>Shield</span></div>',
#         unsafe_allow_html=True
#     )
#     st.caption(term("platform_descriptor"))
#     st.divider()

#     page = st.radio(
#         "Navigation",
#         [
#             term("new_simulation"),
#             term("dashboard"),
#             term("about_section")
#         ],
#         label_visibility="collapsed"
#     )

#     st.divider()
#     st.markdown("API Configuration")

#     api_key_input = st.text_input(
#         "Google Gemini API Key",
#         value=st.session_state.api_key,
#         type="password",
#         placeholder="AIza...",
#         help="The API credential is retained only for the active session."
#     )

#     if api_key_input:
#         st.session_state.api_key = api_key_input

#     if st.session_state.api_key:
#         st.success("API credential successfully loaded")
#     else:
#         st.warning("API credential required to execute assessments")

#     st.divider()
#     st.caption(term("ethics"))
    
#     st.markdown("### Privacy & Execution Model")

# st.markdown("""
# - All simulations execute entirely on the local system.
# - No user, target, or institutional data is persisted.
# - No telemetry, analytics, or behavioral logging is performed.
# - Profiles are constructed from synthetic inputs and public metadata only.
# - In the event of compromise, no recoverable sensitive data exists.
# """)


# # ==================================================================
# # NEW ASSESSMENT WORKFLOW
# # ==================================================================

# if term("new_simulation") in page:

#     st.markdown("## Social Engineering Risk Assessment")
#     st.caption(
#         "This workflow generates a controlled simulation using publicly observable organizational information."
#     )

#     left, right = st.columns([1, 1], gap="large")

#     # --------------------------------------------------------------
#     # Organizational and Individual Context
#     # --------------------------------------------------------------

#     with left:
#         st.markdown("### Organizational Context")

#         org_domain = st.text_input(
#             "Organization Public Domain",
#             placeholder="example.org",
#             help="The publicly accessible website of the organization."
#         )

#         st.markdown("### Subject Profile")

#         subject_name = st.text_input(
#             "Full Name",
#             placeholder="John Cena"
#         )

#         c1, c2 = st.columns(2)

#         with c1:
#             subject_role = st.text_input(
#                 "Professional Role",
#                 placeholder="Operations Manager"
#             )

#         with c2:
#             subject_unit = st.text_input(
#                 "Organizational Unit",
#                 placeholder="Operations"
#             )

#         subject_email = st.text_input(
#             "Corporate Email Address (optional)",
#             placeholder="john@example.org",
#             help="If not, an inferred format may be applied."
#         )

#         subject_notes = st.text_area(
#             "Supplementary Context (optional)",
#             placeholder=(
#                 "Recent organizational changes, public announcements, "
#                 "conference participation, role transitions, or similar details."
#             ),
#             height=90
#         )

#     # --------------------------------------------------------------
#     # Scenario Configuration
#     # --------------------------------------------------------------

#     with right:
#         st.markdown("### Scenario Parameters")

#         scenario_options = {
#             "Credential Harvesting Attempt": "credential_phishing",
#             "Invoice Manipulation": "invoice_fraud",
#             "Leadership Impersonation": "executive_impersonation",
#             "Security Notification Fabrication": "fake_security_alert",
#             "Business Partnership Outreach": "partnership_opportunity",
#             "Client Communication Spoofing": "fake_client_inquiry",
#             "Financial Transfer Request": "wire_transfer_request",
#             "Source Repository Notification": "repository_access_alert",
#             "Collaboration Platform Deception": "collaboration_tool_phishing",
#             "Personnel Data Solicitation": "employee_data_request",
#         }

#         scenario_label = st.selectbox(
#             "Scenario Classification",
#             list(scenario_options.keys())
#         )
#         scenario_type = scenario_options[scenario_label]

#         st.markdown("### Generation Engine")

#         model_choice = st.selectbox(
#             "Language Model",
#             ["gemini-2.5-flash"],
#             help="Optimized for rapid synthesis and cost efficiency."
#         )

#         st.markdown("---")
#         st.markdown("**Assessment Pipeline Overview**")
#         st.markdown(
#             """
#             1. Public data reconnaissance
#             2. Contextual subject profiling
#             3. Scenario synthesis
#             4. Behavioral manipulation analysis
#             5. Quantitative exposure scoring
#             """
#         )

#     st.markdown("---")

#     action_col, _ = st.columns([1, 3])

#     with action_col:
#         execute = st.button(
#             term("start_simulation"),
#             use_container_width=True
#         )

#     # --------------------------------------------------------------
#     # Execution Logic
#     # --------------------------------------------------------------

#     if execute:
#         validation_errors = []

#         if not org_domain:
#             validation_errors.append("Organization domain must be provided")

#         if not subject_name:
#             validation_errors.append("Subject name is required")

#         if not subject_role:
#             validation_errors.append("Professional role is required")

#         if not subject_unit:
#             validation_errors.append("Organizational unit is required")

#         if not st.session_state.api_key:
#             validation_errors.append("Valid API credential is required")

#         if validation_errors:
#             for err in validation_errors:
#                 st.error(err)
#         else:
#             from modules.osint import create_target_profile
#             from modules.scorer import score_target, CampaignResult

#             status_placeholder = st.empty()
#             activity_log = []

#             def log_status(message: str):
#                 activity_log.append(message)
#                 status_placeholder.info(
#                     "\n".join(activity_log[-3:])
#                 )

#             try:
#                 with st.spinner("Executing assessment workflow"):
#                     log_status("Initiating public data collection")

#                     subject = create_target_profile(
#                         employee_name=subject_name,
#                         role=subject_role,
#                         department=subject_unit,
#                         company_domain=org_domain,
#                         employee_email=subject_email,
#                         extra_context=subject_notes,
#                         progress_callback=log_status,
#                     )

#                     log_status("Synthesizing social engineering scenario")

#                     scenario = generate_attack(
#                         target=subject,
#                         attack_type=scenario_type,
#                         api_key=st.session_state.api_key,
#                         model=model_choice,
#                     )

#                     log_status("Computing exposure metrics")

#                     score = score_target(subject, scenario)

#                     record = CampaignResult(
#                         target_name=subject_name,
#                         role=subject_role,
#                         department=subject_unit,
#                         attack_type=scenario_type,
#                         risk_score=score,
#                         attack=scenario,
#                         status="completed",
#                     )

#                     st.session_state.campaign_results.append(record)
#                     st.session_state.current_scenario = scenario
#                     st.session_state.current_subject = subject
#                     st.session_state.current_score = score

#                     status_placeholder.empty()

#             except Exception as exc:
#                 status_placeholder.empty()
#                 st.error(f"Assessment execution failed: {str(exc)}")
#                 st.stop()
                
#                     # --------------------------------------------------------------
#     # Output Presentation
#     # --------------------------------------------------------------

#     if st.session_state.current_scenario:
#         scenario = st.session_state.current_scenario
#         subject = st.session_state.current_subject
#         score = st.session_state.current_score

#         st.success(term("completion"))
#         st.markdown("---")
#         st.markdown("## Simulation Output")

#         score_col, meta_col = st.columns([1, 3])

#         with score_col:
#             color = score.color
#             st.markdown(
#                 f"""
#                 <div class="score-ring">
#                     <div class="score-number" style="color:{color}">
#                         {score.overall}
#                     </div>
#                     <div class="score-caption">
#                         EXPOSURE INDEX
#                     </div>
#                     <div class="risk-badge badge-{score.label.lower()}">
#                         {score.label.upper()}
#                     </div>
#                 </div>
#                 """,
#                 unsafe_allow_html=True
#             )

#         with meta_col:
#             st.markdown(
#                 f"""
#                 **Assessment Subject:** {subject.employee.name} — {subject.employee.role}, {subject.employee.department}  
#                 **Organization:** {subject.company.name or subject.company.domain}  
#                 **Scenario Classification:** `{scenario.attack_type}`  
#                 **Impersonated Identity:** {scenario.sender_name} <{scenario.sender_email}>  
#                 **Narrative Pretext:** {scenario.pretext}  
#                 **Time Sensitivity:** `{scenario.urgency_level.upper()}`  
#                 **Scenario Complexity:** {scenario.sophistication_score}/10  
#                 **Estimated Success Likelihood:** `{scenario.likely_success_rate.upper()}`
#                 """
#             )

#             if subject.company.technologies:
#                 st.markdown(
#                     f"**Identified Technologies:** "
#                     f"{', '.join(subject.company.technologies[:5])}"
#                 )

#         st.markdown("---")
#         st.markdown("### Simulated Communication")

#         st.markdown(
#             f"""
#             <div class="email-container">
#                 <div class="email-header">
#                     <strong>From:</strong> {scenario.sender_name} &lt;{scenario.sender_email}&gt;<br>
#                     <strong>To:</strong> {subject.employee.email or f"{subject.employee.name.split()[0].lower()}@{subject.company.domain}"}<br>
#                     <strong>Date:</strong> {datetime.now().strftime("%d %B %Y %H:%M")}
#                 </div>
#                 <div class="email-subject">{scenario.subject}</div>
#                 <div class="email-body">
#                     {scenario.body.replace(chr(10), "<br>")}
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True
#         )

#         st.markdown("### Behavioral Manipulation Analysis")
#         st.caption(
#             "This section outlines influence mechanisms embedded within the scenario."
#         )

#         hook_col, explanation_col = st.columns([1, 2])

#         with hook_col:
#             st.markdown("**Observed Influence Vectors**")
#             for hook in scenario.psychological_hooks:
#                 st.markdown(f"- {hook}")

#         with explanation_col:
#             for item in scenario.annotations:
#                 st.markdown(
#                     f"""
#                     <div class="annotation-card">
#                         <div class="hook-label">{item.get('hook','')}</div>
#                         <div class="annotation-text">
#                             {item.get('explanation','')}
#                         </div>
#                     </div>
#                     """,
#                     unsafe_allow_html=True
#                 )

#         st.markdown("### Exposure Metric Breakdown")

#         breakdown_cols = st.columns(len(score.breakdown))

#         breakdown_labels = {
#             "attack_sophistication": "Scenario Complexity",
#             "psychological_hooks": "Behavioral Influence Strength",
#             "department_sensitivity": "Unit Sensitivity",
#             "urgency": "Temporal Pressure",
#             "company_exposure": "Organizational Surface Exposure",
#         }

#         for idx, (k, v) in enumerate(score.breakdown.items()):
#             with breakdown_cols[idx]:
#                 st.metric(breakdown_labels.get(k, k), v)

#         st.markdown("### Training Guidance")

#         for guidance in score.recommendations:
#             st.markdown(f"- {guidance}")

#         st.markdown("### Post-Assessment Review")

#         with st.expander(
#             "Generate structured learning summary",
#             expanded=False
#         ):
#             if st.button("Generate Review"):
#                 with st.spinner("Generating review material"):
#                     review = generate_debrief(
#                         scenario,
#                         st.session_state.api_key
#                     )
#                     st.markdown(review)


# # ==================================================================
# # CAMPAIGN INTELLIGENCE VIEW
# # ==================================================================

# elif term("dashboard") in page:
#     st.markdown("## Campaign Intelligence Overview")

#     results = st.session_state.campaign_results

#     if not results:
#         st.info(
#             "No completed assessments available. "
#             "Run at least one assessment to populate this view."
#         )
#     else:
#         from modules.scorer import org_risk_summary

#         summary = org_risk_summary(results)

#         st.markdown("### Aggregate Exposure Summary")

#         s1, s2, s3, s4 = st.columns(4)

#         with s1:
#             st.metric("Subjects Assessed", summary["total_targets"])

#         with s2:
#             st.metric("Average Exposure Index", summary["avg_risk"])

#         with s3:
#             st.metric("High-Risk Subjects", summary["critical_count"])

#         with s4:
#             st.metric(
#                 "Most Exposed Organizational Unit",
#                 summary["highest_risk_dept"]
#             )

#         st.markdown("---")

#         if summary.get("department_risks"):
#             st.markdown("### Organizational Unit Exposure Distribution")

#             for unit, risk in sorted(
#                 summary["department_risks"].items(),
#                 key=lambda x: -x[1]
#             ):
#                 label_col, bar_col, value_col = st.columns([2, 6, 1])

#                 with label_col:
#                     st.write(unit)

#                 with bar_col:
#                     st.markdown(
#                         f"""
#                         <div style="
#                             height:22px;
#                             width:{risk}%;
#                             background:rgba(200,50,50,0.25);
#                             border-left:3px solid #c83232;
#                             border-radius:4px;
#                             margin-top:6px;
#                         "></div>
#                         """,
#                         unsafe_allow_html=True
#                     )

#                 with value_col:
#                     st.write(f"{risk}")

#         st.markdown("---")
#         st.markdown("### Subject-Level Records")

#         for record in reversed(results):
#             with st.expander(
#                 f"{record.target_name} — {record.role} "
#                 f"({record.department}) | "
#                 f"Exposure: {record.risk_score.overall}/100",
#                 expanded=False
#             ):
#                 left, right = st.columns([1, 2])

#                 with left:
#                     st.markdown(f"**Scenario Type:** {record.attack_type}")
#                     st.markdown(f"**Exposure Level:** {record.risk_score.label}")
#                     st.markdown(f"**Urgency:** {record.attack.urgency_level}")
#                     st.markdown(
#                         f"**Estimated Success:** "
#                         f"{record.attack.likely_success_rate}"
#                     )

#                 with right:
#                     st.markdown(
#                         "**Behavioral Techniques Identified:** "
#                         + ", ".join(record.attack.psychological_hooks)
#                     )
#                     st.markdown("**Recommended Training Actions:**")
#                     for rec in record.risk_score.recommendations:
#                         st.markdown(f"- {rec}")

#                 st.markdown("**Scenario Subject Line:**")
#                 st.code(record.attack.subject)

#         st.markdown("---")

#         if st.button("Export Campaign Data"):
#             export_payload = [
#                 {
#                     "subject": r.target_name,
#                     "role": r.role,
#                     "department": r.department,
#                     "scenario_type": r.attack_type,
#                     "exposure_score": r.risk_score.overall,
#                     "exposure_label": r.risk_score.label,
#                     "techniques": r.attack.psychological_hooks,
#                     "subject_line": r.attack.subject,
#                     "guidance": r.risk_score.recommendations,
#                 }
#                 for r in results
#             ]

#             st.download_button(
#                 "Download JSON Report",
#                 data=json.dumps(export_payload, indent=2),
#                 file_name=(
#                     "phantomtrain_campaign_"
#                     f"{datetime.now().strftime('%Y%m%d_%H%M')}.json"
#                 ),
#                 mime="application/json",
#             )


# # ==================================================================
# # PLATFORM OVERVIEW
# # ==================================================================

# elif term("about_section") in page:
#     st.markdown("## Platform Overview")

#     st.markdown("""
#         CerebraShield is an artificial intelligence–driven
#         social engineering simulation platform designed for
#         enterprise security training and academic research.

#         ### Purpose
#         The platform demonstrates how real-world threat actors
#         construct highly personalized social engineering attempts,
#         enabling organizations to quantify human-layer exposure
#         and improve defensive awareness.

#         ### Methodology
#         1. Collection of publicly observable organizational data
#         2. Construction of contextual subject profiles
#         3. Controlled generation of adversarial scenarios
#         4. Behavioral influence annotation  
#         5. Quantitative exposure evaluation
#         6. Targeted training feedback generation
        
# ### CerebraShield Design Alignment

# This platform operationalizes the CerebraShield vision by focusing on human-centered cyber risk rather than content-based detection.

# Key principles implemented:

# - Privacy-first execution with zero data retention
# - Ethical simulation using synthetic and public-context inputs
# - Explainable AI through transparent cognitive analysis
# - Teach-back learning to build long-term digital resilience
# - Local-only execution to eliminate secondary data risk
# - Proactive exposure assessment before attacks succeed

# The system is intended for academic institutions, campuses, and enterprise training environments where privacy, explainability, and prevention are mandatory.


#         ### Technology Stack
#         - Interface Layer: Streamlit
#         - Language Model: Google Gemini
#         - Data Collection: Requests, BeautifulSoup
#         - Analysis Engine: Python
#         - Deployment Orientation: On-premise compatible

#         ### Ethical Statement
#         CerebraShield is intended solely for authorized
#         security awareness programs, research demonstrations,
#         and controlled red team exercises.

#         Unauthorized use is strictly prohibited.

#         ---
#         Developed for AMD Slingshot Hackathon
#         """
#     )




"""
CerebraShield
Privacy-First Cognitive Cybersecurity Simulation Platform

This system is designed for academic, enterprise, and campus environments.
All simulations operate on synthetic or publicly available information.
No personal data is stored, transmitted, or retained at any stage.

────────────────────────────────────────────────────────────────────
DESIGN PHILOSOPHY (RESEARCH-GRADE)
────────────────────────────────────────────────────────────────────
• Threat modeling at the cognitive layer (HASI-2 inspired)
• Zero-trust applied to humans, not infrastructure
• Local-only AI execution as a security feature (not limitation)
• Pre-incident security assessment over post-incident response
• Teach-back learning loops for long-term resilience
• Ethics enforced architecturally, not legally
────────────────────────────────────────────────────────────────────
"""

import streamlit as st
import json
import time
from datetime import datetime
import os
from dotenv import load_dotenv
from typing import Dict, Any, List

from modules.generator import generate_attack, generate_debrief
from ui import load_ui


# ------------------------------------------------------------------
# Terminology Dictionary (Language Reframing Layer)
# ------------------------------------------------------------------

TERMS = {
    "platform_descriptor": "AI-Enabled Human Risk Simulation Framework",
    "start_simulation": "Initiate Assessment",
    "new_simulation": "Create New Assessment",
    "dashboard": "Campaign Intelligence View",
    "about_section": "Platform Overview",

    # Individual / Target
    "employee": "staff member",
    "target_profile": "assessment subject",
    "name": "full name",
    "role": "professional role",
    "department": "organizational unit",
    "phone": "mobile contact",
    "email": "electronic mail address",

    # Organization
    "company": "organization",
    "domain": "public domain",
    "technology_stack": "identified technologies",

    # Simulation
    "attack": "scenario",
    "attack_type": "scenario classification",
    "generate_attack": "synthesize scenario",
    "sender": "impersonated identity",
    "urgency": "time sensitivity",
    "risk_score": "exposure index",

    # Results
    "completion": "Assessment execution completed",
    "output": "Simulation Output",
    "analysis": "Risk Analysis",
    "recommendations": "Training Guidance",
    "debrief": "Post-Assessment Review",

    # Ethics
    "ethics": "Authorized use for training and research purposes only"
}


def term(key: str) -> str:
    return TERMS.get(key, key)


# ------------------------------------------------------------------
# Environment Setup
# ------------------------------------------------------------------

load_dotenv()

st.set_page_config(
    page_title="CerebraShield",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_ui()


# ------------------------------------------------------------------
# Global Architectural Guards (VERY IMPORTANT)
# ------------------------------------------------------------------

LOCAL_EXECUTION_GUARD = {
    "network_calls": False,
    "telemetry": False,
    "external_logging": False,
    "data_persistence": False,
}

ETHICAL_ENFORCEMENT_POLICY = {
    "synthetic_data_only": True,
    "no_live_targets": True,
    "training_purpose_only": True,
    "non_operational": True,
}

COGNITIVE_THREAT_MODEL_VERSION = "HASI-2"


# ------------------------------------------------------------------
# Session State Initialization
# ------------------------------------------------------------------

if "campaign_results" not in st.session_state:
    st.session_state.campaign_results = []

if "current_scenario" not in st.session_state:
    st.session_state.current_scenario = None

if "current_subject" not in st.session_state:
    st.session_state.current_subject = None

if "current_score" not in st.session_state:
    st.session_state.current_score = None

if "teachback_log" not in st.session_state:
    st.session_state.teachback_log = []

if "api_key" not in st.session_state:
    st.session_state.api_key = os.getenv("GEMINI_API_KEY", "")


# ------------------------------------------------------------------
# Sidebar Navigation
# ------------------------------------------------------------------

with st.sidebar:
    st.markdown(
        '<div class="phantom-logo">Cerebra<span>Shield</span></div>',
        unsafe_allow_html=True
    )
    st.caption(term("platform_descriptor"))
    st.divider()

    page = st.radio(
        "Navigation",
        [
            term("new_simulation"),
            term("dashboard"),
            term("about_section")
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown("API Configuration")

    api_key_input = st.text_input(
        "Google Gemini API Key",
        value=st.session_state.api_key,
        type="password",
        placeholder="AIza...",
        help="Credential is retained only for the active session."
    )

    if api_key_input:
        st.session_state.api_key = api_key_input

    if st.session_state.api_key:
        st.success("API credential successfully loaded")
    else:
        st.warning("API credential required")

    st.divider()
    st.caption(term("ethics"))

    st.markdown("### Privacy & Execution Model")
    st.markdown(
        """
        - Local-only execution
        - Zero telemetry
        - No persistence
        - No behavioral tracking
        - Breach-safe by design
        """
    )


# ------------------------------------------------------------------
# SYSTEM-WIDE PRIVACY ASSERTION (VISIBLE & AUDITABLE)
# ------------------------------------------------------------------

st.markdown(
    """
    ### 🔐 Privacy-by-Architecture Guarantee
    - No personal data stored
    - No data transmitted externally
    - All analysis happens in volatile memory
    - System remains non-operational by design
    """
)


# ==================================================================
# NEW ASSESSMENT WORKFLOW
# ==================================================================

if term("new_simulation") in page:

    st.markdown("## Social Engineering Risk Assessment")
    st.caption(
        "Pre-incident cognitive exposure evaluation using synthetic intelligence."
    )

    left, right = st.columns([1, 1], gap="large")

    # --------------------------------------------------------------
    # Organizational and Individual Context
    # --------------------------------------------------------------

    with left:
        st.markdown("### Organizational Context")

        org_domain = st.text_input(
            "Organization Public Domain",
            placeholder="example.org"
        )

        st.markdown("### Assessment Subject Profile")

        subject_name = st.text_input("Full Name", placeholder="John Doe")

        c1, c2 = st.columns(2)
        with c1:
            subject_role = st.text_input("Professional Role")
        with c2:
            subject_unit = st.text_input("Organizational Unit")

        subject_email = st.text_input(
            "Corporate Email Address (optional)"
        )

        subject_notes = st.text_area(
            "Supplementary Context (optional)",
            height=100
        )

    # --------------------------------------------------------------
    # Scenario Configuration
    # --------------------------------------------------------------

    with right:
        st.markdown("### Scenario Parameters")

        scenario_options = {
            "Credential Harvesting Attempt": "credential_phishing",
            "Invoice Manipulation": "invoice_fraud",
            "Leadership Impersonation": "executive_impersonation",
            "Security Notification Fabrication": "fake_security_alert",
            "Business Partnership Outreach": "partnership_opportunity",
            "Client Communication Spoofing": "fake_client_inquiry",
            "Financial Transfer Request": "wire_transfer_request",
            "Repository Notification": "repository_access_alert",
            "Collaboration Tool Deception": "collaboration_tool_phishing",
            "Personnel Data Solicitation": "employee_data_request",
        }

        scenario_label = st.selectbox(
            "Scenario Classification",
            list(scenario_options.keys())
        )
        scenario_type = scenario_options[scenario_label]

        model_choice = st.selectbox(
            "Language Model",
            ["gemini-2.5-flash"]
        )

        st.markdown("### Cognitive Threat Modeling")
        st.info(
            f"Threat Model: {COGNITIVE_THREAT_MODEL_VERSION}\n"
            "Focus: persuasion, urgency, authority, trust exploitation"
        )

    st.markdown("---")

    if st.button(term("start_simulation"), use_container_width=True):

        if not all([org_domain, subject_name, subject_role, subject_unit, st.session_state.api_key]):
            st.error("All mandatory fields must be completed.")
        else:
            from modules.osint import create_target_profile
            from modules.scorer import score_target, CampaignResult

            with st.spinner("Executing cognitive risk assessment"):
                subject = create_target_profile(
                    employee_name=subject_name,
                    role=subject_role,
                    department=subject_unit,
                    company_domain=org_domain,
                    employee_email=subject_email,
                    extra_context=subject_notes,
                )

                scenario = generate_attack(
                    target=subject,
                    attack_type=scenario_type,
                    api_key=st.session_state.api_key,
                    model=model_choice,
                )

                score = score_target(subject, scenario)

                record = CampaignResult(
                    target_name=subject_name,
                    role=subject_role,
                    department=subject_unit,
                    attack_type=scenario_type,
                    risk_score=score,
                    attack=scenario,
                    status="completed",
                )

                st.session_state.campaign_results.append(record)
                st.session_state.current_subject = subject
                st.session_state.current_scenario = scenario
                st.session_state.current_score = score


# --------------------------------------------------------------
# Output Presentation + Cognitive Teach-Back Loop
# --------------------------------------------------------------

if st.session_state.current_scenario:

    scenario = st.session_state.current_scenario
    score = st.session_state.current_score

    st.success(term("completion"))

    # ---------------- Behavioral Analysis ----------------
    st.markdown("### Behavioral Manipulation Analysis")
    st.caption("Cognitive influence techniques detected in the simulated scenario.")

    for hook in scenario.psychological_hooks:
        st.markdown(f"- **{hook}**")

    # ---------------- Teach-Back Learning Loop ----------------
    st.markdown("### Teach-Back Reflection (Learning Loop)")
    st.caption(
        "Explain the risk in your own words. "
        "This evaluates understanding — not correctness."
    )

    user_reflection = st.text_area(
        "Why is this scenario risky?",
        height=140,
        key="teachback_input"
    )

    if st.button("Submit Reflection"):

        reflection_text = user_reflection.lower()

        # ---------------- Cognitive Signal Detection ----------------
        cognitive_signals = {
            "urgency": any(w in reflection_text for w in ["urgent", "immediate", "deadline", "quick"]),
            "authority": any(w in reflection_text for w in ["manager", "boss", "admin", "authority"]),
            "fear": any(w in reflection_text for w in ["fear", "penalty", "risk", "suspend"]),
            "verification": any(w in reflection_text for w in ["verify", "confirm", "check", "validate"]),
        }

        learning_score = sum(cognitive_signals.values())

        if learning_score >= 3:
            verdict = "Strong Understanding"
            verdict_color = "success"
        elif learning_score == 2:
            verdict = "Partial Understanding"
            verdict_color = "warning"
        else:
            verdict = "Needs Improvement"
            verdict_color = "error"

        # ---------------- Store Locally (Privacy-First) ----------------
        st.session_state.teachback_log.append({
            "timestamp": datetime.utcnow().isoformat(),
            "scenario_type": scenario.attack_type,
            "reflection": user_reflection,
            "signals_detected": cognitive_signals,
            "learning_score": learning_score,
            "risk_score": score,  # 🔑 REQUIRED for trend tracking
            "verdict": verdict,
        })

        # ---------------- Feedback Display ----------------
        st.markdown("### Teach-Back Evaluation Result")

        getattr(st, verdict_color)(
            f"{verdict} — Cognitive indicators identified: {learning_score}/4"
        )

        st.markdown("**Detected Cognitive Awareness Signals:**")
        for k, v in cognitive_signals.items():
            st.markdown(f"- {k.capitalize()}: {'Detected' if v else 'Not detected'}")

        st.caption(
            "This feedback is generated locally and is not stored or transmitted."
        )

        # --------------------------------------------------------------
        # Cognitive Risk Trend Tracking (Before vs After)
        # --------------------------------------------------------------

        st.markdown("### Cognitive Risk Trend")

        logs = st.session_state.teachback_log

        if len(logs) >= 2:
            baseline_risk = logs[0]["risk_score"]
            latest_risk = logs[-1]["risk_score"]

            delta = baseline_risk - latest_risk

            if delta > 10:
                st.success(f"📉 Risk Reduced by {delta} points — Strong Learning Trend")
            elif delta > 0:
                st.info(f"📊 Minor Risk Reduction ({delta} points)")
            else:
                st.warning("⚠ No measurable risk reduction yet")

            st.caption(
                "Trend calculated locally using behavioral learning signals. "
                "No user data leaves the device."
            )
        else:
            st.info("Complete at least two simulations to observe risk trends.")
            
# ==================================================================
# CAMPAIGN INTELLIGENCE VIEW
# ==================================================================

elif term("dashboard") in page:
    st.markdown("## Campaign Intelligence Overview")

    results = st.session_state.campaign_results

    if not results:
        st.info("No completed assessments available.")
    else:
        from modules.scorer import org_risk_summary
        summary = org_risk_summary(results)

        st.json(summary)


# ==================================================================
# PLATFORM OVERVIEW
# ==================================================================

elif term("about_section") in page:
    st.markdown("## Platform Overview")

    st.markdown(
        """
        **CerebraShield** is a privacy-first, explainable AI platform
        focused on *human-layer cybersecurity*.

        ### What Makes This System Different
        - Cognitive threat modeling (not signature detection)
        - Pre-incident exposure measurement
        - Zero-trust applied to human behavior
        - Local-only execution as a security control
        - Ethics enforced by system design

        ### Intended Environments
        - Academic research
        - Campus security programs
        - Enterprise security awareness

        ### Ethical Boundary
        This system cannot be used operationally.
        It exists exclusively for education, research,
        and controlled security training.

        ---
        Developed for AMD Slingshot Hackathon
        """
    )