import streamlit as st
import cv2
import numpy as np
import pandas as pd
import sqlite3
from engine import init_db, run_detection, save_alert

init_db()
st.set_page_config(page_title="IntelliSense AI", layout="wide")

# Sidebar Navigation
st.sidebar.title("🛠️ Project Controls")
page = st.sidebar.selectbox("Go to", ["Live Detection", "Analytics History"])

if page == "Live Detection":
    st.title("🛡️ Real-Time Safety Monitor")
    
    uploaded_file = st.file_uploader("Upload Floor Feed", type=['jpg', 'png'])
    
    if uploaded_file:
        # Convert upload to OpenCV format
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        frame = cv2.imdecode(file_bytes, 1)
        
        # Process Image
        processed_img, person_count = run_detection(frame)
        
        col1, col2 = st.columns([2, 1])
        col1.image(processed_img, channels="BGR", use_container_width=True)
        
        with col2:
            st.metric("Current Personnel", person_count)
            if person_count > 4:
                st.error("🚨 Crowd Limit Exceeded!")
                if st.button("Log Violation"):
                    save_alert("Crowd Limit", person_count)
                    st.toast("Saved to Database!")
            else:
                st.success("Safe Occupancy")

elif page == "Analytics History":
    st.title("📊 Incident Logs & Trends")
    conn = sqlite3.connect('factory_data.db')
    df = pd.read_sql_query("SELECT * FROM alerts", conn)
    
    if not df.empty:
        st.write("### Past Violation Records")
        st.dataframe(df, use_container_width=True)
        
        # Simple Data Science Visualization
        import plotly.express as px
        fig = px.pie(df, names='issue', title="Violation Distribution")
        st.plotly_chart(fig)
    else:
        st.info("No logs recorded yet. Upload an image in the Monitor tab!")