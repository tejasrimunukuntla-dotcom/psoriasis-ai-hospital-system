import streamlit as st
import pandas as pd
import utils.ml as ml

from utils.db import (
    init_db,
    register_user,
    validate_user,
    save_history,
    get_history
)

from utils.report import generate_report


# =====================================================
# INITIALIZATION
# =====================================================

st.set_page_config(
    page_title="Welcome to Psoriasis Detection System ",
    page_icon="🏥",
    layout="wide"
)

init_db()

model = ml.load_model()


# =====================================================
# LOAD CSS
# =====================================================

def load_css():
    try:
        with open("assets/style.css", "r", encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except:
        pass


load_css()


# =====================================================
# SESSION
# =====================================================

if "login" not in st.session_state:
    st.session_state.login = False

if "user" not in st.session_state:
    st.session_state.user = None


# =====================================================
# LOGIN / REGISTER
# =====================================================

def login():

    st.title("🏥 Welcome to Psoriasis Detection System")

    login_tab, register_tab = st.tabs(
        ["🔑 Login", "📝 Register"]
    )

    # ---------------- LOGIN ----------------

    with login_tab:

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            login_btn = st.form_submit_button(
                "Login"
            )

        if login_btn:

            if validate_user(username, password):

                st.session_state.login = True
                st.session_state.user = username

                st.success("Login Successful ✅")
                st.rerun()

            else:

                st.error("Invalid Username or Password")

    # ---------------- REGISTER ----------------

    with register_tab:

        with st.form("register_form"):

            new_username = st.text_input(
                "Create Username"
            )

            new_password = st.text_input(
                "Create Password",
                type="password"
            )

            register_btn = st.form_submit_button(
                "Register"
            )

        if register_btn:

            if new_username.strip() == "" or new_password.strip() == "":

                st.warning("Please fill all fields.")

            else:

                success = register_user(
                    new_username,
                    new_password
                )

                if success:

                    st.success(
                        "Registration Successful 🎉"
                    )

                else:

                    st.error(
                        "Username already exists."
                    )


# =====================================================
# AI PREDICTION
# =====================================================

def predict(features):

    result = ml.predict_disease(
        model,
        features
    )

    return (
        result["diagnosis"],
        result["severity"],
        result["confidence"]
    )


# =====================================================
# MAIN APPLICATION
# =====================================================

def app():

    st.sidebar.title("🏥 PSORIASIS DETECTION")

    st.sidebar.success(
        f"👤 {st.session_state.user}"
    )

    page = st.sidebar.radio(

        "Navigation",

        [

            "🏠 Dashboard",

            "🔬 Diagnosis",

            "📜 History",

            "🚪 Logout"

        ]

    )
    # =====================================================
    # DASHBOARD
    # =====================================================

    if page == "🏠 Dashboard":

        st.title("🏥 Dermatology Dashboard")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "System Status",
                "🟢 Active"
            )

        with col2:
            st.metric(
                "AI Model",
                "Random Forest"
            )

        with col3:
            st.metric(
                "Disease Classes",
                "5 Types"
            )

        st.markdown("---")

        st.info(
            """
            Welcome to the AI-powered Psoriasis Clinical Decision Support System.

            ✔ Symptom-based Analysis

            ✔ 5-Class Psoriasis Prediction

            ✔ Severity Assessment

            ✔ Confidence Score

            ✔ Medical Report Generation
            """
        )

    # =====================================================
    # DIAGNOSIS
    # =====================================================

    elif page == "🔬 Diagnosis":

        st.title("🩺 Clinical Assessment")

        st.subheader("👤 Patient Information")

        col1, col2, col3 = st.columns(3)

        with col1:
            patient_name = st.text_input(
                "Patient Name"
            )

        with col2:
            age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=25
            )

        with col3:
            gender = st.selectbox(
                "Gender",
                [
                    "Male",
                    "Female",
                    "Other"
                ]
            )

        st.markdown("---")

        tab1, tab2, tab3, tab4 = st.tabs(

            [

                "Skin Symptoms",

                "Lesion Pattern",

                "Body Impact",

                "Triggers"

            ]

        )

        # =========================
        # TAB 1
        # =========================

        with tab1:

            redness = st.slider(
                "Redness",
                0,
                10,
                5
            )

            scaling = st.slider(
                "Scaling",
                0,
                10,
                5
            )

            itching = st.slider(
                "Itching",
                0,
                10,
                5
            )

            thickness = st.slider(
                "Thickness",
                0,
                10,
                5
            )

            burning = st.slider(
                "Burning",
                0,
                10,
                5
            )

        # =========================
        # TAB 2
        # =========================

        with tab2:

            lesion_size = st.slider(
                "Lesion Size",
                0,
                10,
                5
            )

            lesion_count = st.slider(
                "Lesion Count",
                0,
                10,
                5
            )

            symmetry = st.slider(
                "Symmetry",
                0,
                10,
                5
            )

        # =========================
        # TAB 3
        # =========================

        with tab3:

            body_area = st.slider(
                "Body Area",
                0,
                10,
                5
            )

            nail = st.slider(
                "Nail Involvement",
                0,
                10,
                5
            )

            joint = st.slider(
                "Joint Pain",
                0,
                10,
                5
            )

        # =========================
        # TAB 4
        # =========================

        with tab4:

            duration = st.slider(
                "Duration",
                0,
                10,
                5
            )

            flare = st.slider(
                "Flare Frequency",
                0,
                10,
                5
            )

            progression = st.slider(
                "Progression",
                0,
                10,
                5
            )

            stress = st.slider(
                "Stress Level",
                0,
                10,
                5
            )

        features = [

            redness,
            scaling,
            itching,
            thickness,
            burning,

            lesion_size,
            lesion_count,
            symmetry,

            body_area,
            nail,
            joint,

            duration,
            flare,
            progression,
            stress

        ]

        st.markdown("---")

        run_prediction = st.button(
            "🧠 Run Diagnosis",
            use_container_width=True
        )

        if run_prediction:

            if patient_name.strip() == "":

                st.warning(
                    "Please enter the patient name."
                )

            else:

                diagnosis, severity, confidence = predict(
                    features
                )

                st.success(
                    f"🩺 Diagnosis : {diagnosis}"
                )

                st.info(
                    f"📊 Severity : {severity}"
                )

                st.info(
                    f"🎯 Confidence : {confidence:.2f}%"
                )
                # ==========================================
                # SAVE TO DATABASE
                # ==========================================

                save_history(
                    st.session_state.user,
                    patient_name,
                    age,
                    gender,
                    diagnosis,
                    severity,
                    confidence
                )

                # ==========================================
                # GENERATE PDF REPORT
                # ==========================================

                pdf_file = generate_report(
                    patient_name,
                    age,
                    gender,
                    features,
                    diagnosis,
                    severity,
                    confidence
                )

                with open(pdf_file, "rb") as pdf:

                    st.download_button(
                        label="📄 Download Medical Report (PDF)",
                        data=pdf,
                        file_name="Psoriasis_Report.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )

                # ==========================================
                # CSV EXPORT
                # ==========================================

                csv_df = pd.DataFrame({

                    "Patient Name": [patient_name],
                    "Age": [age],
                    "Gender": [gender],

                    "Diagnosis": [diagnosis],
                    "Severity": [severity],
                    "Confidence (%)": [confidence],

                    "Redness": [redness],
                    "Scaling": [scaling],
                    "Itching": [itching],
                    "Thickness": [thickness],
                    "Burning": [burning],

                    "Lesion Size": [lesion_size],
                    "Lesion Count": [lesion_count],
                    "Symmetry": [symmetry],

                    "Body Area": [body_area],
                    "Nail Involvement": [nail],
                    "Joint Pain": [joint],

                    "Duration": [duration],
                    "Flare Frequency": [flare],
                    "Progression": [progression],
                    "Stress": [stress]

                })

                csv = csv_df.to_csv(index=False).encode("utf-8")

                st.download_button(

                    label="📊 Download Clinical Report (CSV)",

                    data=csv,

                    file_name="Psoriasis_Report.csv",

                    mime="text/csv",

                    use_container_width=True
                )

    # =====================================================
    # HISTORY
    # =====================================================

    elif page == "📜 History":

        st.title("📜 Patient History")

        rows = get_history(
            st.session_state.user
        )

        if len(rows) == 0:

            st.warning(
                "No patient history available."
            )

        else:

            history_df = pd.DataFrame(

                rows,

                columns=[

                    "Patient Name",

                    "Age",

                    "Gender",

                    "Diagnosis",

                    "Severity",

                    "Confidence (%)",

                    "Date"

                ]

            )

            st.dataframe(            
                history_df,
                use_container_width=True,
                # hide_index=True
            )        
    # =====================================================
    # LOGOUT
    # =====================================================

    elif page == "🚪 Logout":

        st.session_state.login = False
        st.session_state.user = None

        st.success("Logged out successfully.")

        st.rerun()


# =====================================================
# RUN APPLICATION
# =====================================================

if not st.session_state.login:

    login()

else:

    app()