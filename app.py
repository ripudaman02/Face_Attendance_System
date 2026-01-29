import streamlit as st
import cv2
import pandas as pd
from face_utils import register_face, recognize_face
from attendance import mark_attendance

st.set_page_config(page_title="Face Attendance", layout="centered")
st.title("Face Authentication Attendance System")

run = st.checkbox("Start Camera")
action = st.radio("Action", ["Register", "Punch In", "Punch Out"])

# Show name input ONLY for Register
name = ""
if action == "Register":
    name = st.text_input("Enter Name")

# ---------------- CAMERA ----------------
camera = cv2.VideoCapture(0)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

frame = None

if run:
    ret, frame = camera.read()
    if ret:
        st.image(frame, channels="BGR")
    else:
        st.error("Camera not accessible")

# ---------------- SUBMIT ----------------
if st.button("Submit"):
    if frame is None:
        st.error("Camera frame not available")

    else:
        processed = cv2.convertScaleAbs(frame, alpha=1.3, beta=30)

        if action == "Register":
            if name.strip() == "":
                st.error("Please enter name")
            else:
                if register_face(name, processed):
                    st.success("✅ Face Registered Successfully")
                else:
                    st.error("❌ Registration failed (ensure ONE clear face)")

        else:
            user = recognize_face(processed)

            if user:
                mark_attendance(user, action, status="Success")
                st.success(f"✅ {action} marked for {user}")
            else:
                # 🔥 LOG FAILED ATTEMPT
                mark_attendance(
                    name="Unknown",
                    action=f"{action}",
                    status="Failed"
                )
                st.error("❌ Face not recognized (attempt logged)")

camera.release()

# ---------------- LAST 4 TRANSACTIONS ----------------
st.markdown("---")
st.subheader("🕒 Last 4 Attendance Records")

if pd.io.common.file_exists("attendance.csv"):
    df = pd.read_csv("attendance.csv")

    if len(df) > 0:
        last_4 = df.tail(4).iloc[::-1]
        st.dataframe(last_4, use_container_width=True)
    else:
        st.info("No attendance records yet")
else:
    st.info("No attendance records yet")
