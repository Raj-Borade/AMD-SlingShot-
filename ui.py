# import streamlit as st

# def load_ui():
#     st.markdown("""
#     <style>

  
#     html, body, [class*="css"] {
#         font-family: 'Inter', 'Segoe UI', system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
#         scroll-behavior: smooth;
#     }

#     * {
#         transition: background-color 0.25s ease,
#                     color 0.25s ease,
#                     border 0.25s ease,
#                     box-shadow 0.25s ease,
#                     transform 0.25s ease;
#     }

#     [data-testid="stAppViewContainer"] {
#         background:
#             radial-gradient(1200px at 10% 10%, #1b2357 0%, transparent 45%),
#             radial-gradient(900px at 90% 20%, #3a0ca3 0%, transparent 40%),
#             linear-gradient(180deg, #070b1a 0%, #03050c 100%);
#         color: #e9ecf1;
#     }

#     [data-testid="stSidebar"] {
#         background: linear-gradient(180deg, #0b1026 0%, #060817 100%);
#         border-right: 1px solid rgba(255,255,255,0.08);
#     }

   
#     h1 {
#         font-size: 2.4rem;
#         font-weight: 900;
#         letter-spacing: -0.04em;
#     }

#     h2 {
#         font-size: 1.8rem;
#         font-weight: 800;
#         letter-spacing: -0.03em;
#     }

#     h3 {
#         font-size: 1.3rem;
#         font-weight: 700;
#         letter-spacing: -0.02em;
#     }


#     .glass {
#         background: linear-gradient(
#             180deg,
#             rgba(255,255,255,0.08),
#             rgba(255,255,255,0.03)
#         );
#         backdrop-filter: blur(16px);
#         -webkit-backdrop-filter: blur(16px);
#         border-radius: 20px;
#         border: 1px solid rgba(255,255,255,0.12);
#         padding: 24px;
#         box-shadow:
#             0 10px 40px rgba(0,0,0,0.6),
#             inset 0 1px 0 rgba(255,255,255,0.05);
#     }

 
#     =============================== */
#     input, textarea, select {
#         background: rgba(255,255,255,0.06) !important;
#         color: #ffffff !important;
#         border-radius: 14px !important;
#         border: 1px solid rgba(255,255,255,0.16) !important;
#         padding: 10px !important;
#     }

#     input:focus, textarea:focus, select:focus {
#         border: 1px solid #7c7cff !important;
#         box-shadow: 0 0 0 2px rgba(124,124,255,0.25) !important;
#     }

#     .stButton button {
#         width: 100%;
#         background: linear-gradient(135deg, #7c7cff 0%, #ff4bd8 100%);
#         color: #ffffff;
#         font-weight: 800;
#         border: none;
#         border-radius: 16px;
#         padding: 0.8rem 1rem;
#         letter-spacing: 0.02em;
#         box-shadow:
#             0 8px 30px rgba(124,124,255,0.55);
#     }

#     .stButton button:hover {
#         transform: translateY(-2px) scale(1.02);
#         box-shadow:
#             0 12px 45px rgba(255,75,216,0.75);
#     }

#     .stButton button:active {
#         transform: scale(0.98);
#     }

#     [data-testid="stMetricValue"] {
#         font-size: 2.6rem !important;
#         font-weight: 900 !important;
#         color: #ff4bd8 !important;
#     }


#     div[data-testid="stExpander"] {
#         background: rgba(255,255,255,0.05);
#         border-radius: 16px;
#         border: 1px solid rgba(255,255,255,0.12);
#         box-shadow: inset 0 0 0 1px rgba(255,255,255,0.03);
#     }

 
#     .email-box {
#         background: linear-gradient(180deg, #05081a, #030512);
#         border-radius: 18px;
#         padding: 24px;
#         border: 1px solid rgba(255,255,255,0.12);
#         font-family: 'JetBrains Mono', monospace;
#         box-shadow:
#             inset 0 0 30px rgba(0,0,0,0.9),
#             0 10px 30px rgba(0,0,0,0.6);
#     }


#     .badge {
#         display: inline-block;
#         padding: 6px 18px;
#         border-radius: 999px;
#         font-size: 0.75rem;
#         font-weight: 900;
#         letter-spacing: 1px;
#     }

#     .critical {
#         background: rgba(255,0,51,0.15);
#         color: #ff0033;
#         border: 1px solid #ff0033;
#     }

#     .high {
#         background: rgba(255,107,0,0.15);
#         color: #ff6b00;
#         border: 1px solid #ff6b00;
#     }

#     .medium {
#         background: rgba(255,179,0,0.15);
#         color: #ffb300;
#         border: 1px solid #ffb300;
#     }

#     .low {
#         background: rgba(0,255,153,0.15);
#         color: #00ff99;
#         border: 1px solid #00ff99;
#     }


#     ::-webkit-scrollbar {
#         width: 8px;
#     }

#     ::-webkit-scrollbar-track {
#         background: #02040c;
#     }

#     ::-webkit-scrollbar-thumb {
#         background: linear-gradient(180deg, #7c7cff, #ff4bd8);
#         border-radius: 10px;
#     }

#     </style>
#     """, unsafe_allow_html=True)




import streamlit as st

def load_ui():
    st.markdown(
        """
        <style>
        /* -------------------------------
           Global Theme
        --------------------------------*/
        html, body, [class*="css"]  {
            font-family: 'Inter', 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #0b0f1a, #111827);
            color: #e5e7eb;
        }

        /* Platform Logo */
        .phantom-logo {
            font-size: 30px;
            font-weight: 700;
            letter-spacing: 0.5px;
            color: #e5e7eb;
        }

        .phantom-logo span {
            color: #38bdf8;
        }

        /* -------------------------------
           Intelligence Panels
        --------------------------------*/
        .intel-panel {
            background: rgba(17, 24, 39, 0.75);
            border: 1px solid rgba(56, 189, 248, 0.25);
            border-radius: 14px;
            padding: 18px 22px;
            margin-bottom: 18px;
            box-shadow: 0 0 0 transparent;
            transition: all 0.35s ease;
        }

        .intel-panel:hover {
            box-shadow: 0 0 28px rgba(56, 189, 248, 0.25);
            transform: translateY(-2px);
        }

        .intel-title {
            font-size: 16px;
            font-weight: 600;
            color: #38bdf8;
            margin-bottom: 6px;
            text-transform: uppercase;
            letter-spacing: 0.06em;
        }

        .intel-body {
            font-size: 14px;
            line-height: 1.6;
            color: #d1d5db;
        }

        /* -------------------------------
           Zero Trust / Ethics Blocks
        --------------------------------*/
        .trust-block {
            background: rgba(127, 29, 29, 0.25);
            border-left: 4px solid #ef4444;
            padding: 14px 16px;
            border-radius: 8px;
            margin: 14px 0;
        }

        .ethics-block {
            background: rgba(15, 118, 110, 0.25);
            border-left: 4px solid #14b8a6;
            padding: 14px 16px;
            border-radius: 8px;
            margin: 14px 0;
        }

        /* -------------------------------
           Score Ring Enhancements
        --------------------------------*/
        .score-ring {
            background: radial-gradient(circle at top, #1f2937, #020617);
            border-radius: 50%;
            width: 180px;
            height: 180px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            border: 2px solid rgba(56, 189, 248, 0.35);
            box-shadow: 0 0 35px rgba(56, 189, 248, 0.2);
        }

        .score-number {
            font-size: 44px;
            font-weight: 800;
        }

        .score-caption {
            font-size: 12px;
            opacity: 0.75;
        }

        /* -------------------------------
           Email Container
        --------------------------------*/
        .email-container {
            background: #020617;
            border: 1px solid #1f2937;
            border-radius: 12px;
            padding: 18px;
        }

        .email-header {
            font-size: 13px;
            opacity: 0.85;
            margin-bottom: 12px;
        }

        .email-subject {
            font-weight: 600;
            margin-bottom: 10px;
        }

        .email-body {
            font-size: 14px;
            line-height: 1.7;
        }
        </style>
        """,
        unsafe_allow_html=True
    )