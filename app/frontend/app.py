"""RoadIntel AI Streamlit Dashboard — professional version."""
import streamlit as st
import requests
import io
import pandas as pd
import base64

API_URL = "http://127.0.0.1:8000"

# ------------------------- Page config -------------------------
st.set_page_config(
    page_title="RoadIntel AI",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------- Session state -------------------------
if "history" not in st.session_state:
    st.session_state.history = []


@st.cache_data(ttl=5)
def api_health():
    try:
        r = requests.get(f"{API_URL}/health", timeout=3)
        return r.status_code == 200
    except Exception:
        return False


@st.cache_data(ttl=5)
def get_stats():
    try:
        r = requests.get(f"{API_URL}/stats", timeout=3)
        return r.json().get("stats", [])
    except Exception:
        return []


# ------------------------- Sidebar -------------------------
st.sidebar.title("🏗️ RoadIntel AI")
st.sidebar.caption("AI-powered road damage intelligence")

st.sidebar.markdown("---")
st.sidebar.header("⚙️ Settings")
CONF = st.sidebar.slider("Confidence threshold", 0.05, 0.95, 0.25, 0.05)

st.sidebar.markdown("---")
if api_health():
    st.sidebar.success("✅ Backend online")
else:
    st.sidebar.error("❌ Backend offline")
    st.sidebar.code("uvicorn app.backend.main:app --reload", language="bash")

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
**About**
- Model: YOLOv8n (RDD2022 India)
- Classes: cracks & potholes
- Severity: heuristic v1
"""
)

# ------------------------- Main header -------------------------
st.title("🏗️ RoadIntel AI")
st.caption("Detect road damage from photographs, classify damage types, estimate severity, and generate maintenance reports.")

tab_upload, tab_stats, tab_map, tab_about = st.tabs(["📤 Analyze Image", "📊 Statistics", "🗺️ Damage Map", "ℹ️ About"])

# ========================= TAB: Upload =========================
with tab_upload:
    col_up, col_res = st.columns([1, 2])

    with col_up:
        st.subheader("Input")
        uploaded_file = st.file_uploader(
            "Choose a road image",
            type=["jpg", "jpeg", "png", "bmp"],
        )

        if uploaded_file is not None:
            st.image(uploaded_file, caption="Original", use_column_width=True)

    with col_res:
        st.subheader("Results")
        if uploaded_file is not None:
            with st.spinner("Running detection..."):
                try:
                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type or "image/jpeg",
                        )
                    }
                    r = requests.post(f"{API_URL}/upload-image", files=files, timeout=60)
                    r.raise_for_status()
                    result = r.json()
                except requests.exceptions.ConnectionError:
                    st.error("Backend offline. Start it first (see sidebar).")
                    result = None
                except Exception as e:
                    st.error(f"Request failed: {e}")
                    result = None

            if result:
                total = result["total_detections"]
                st.success(f"Analysis complete — **{total}** damage(s) detected.")

                # Annotated image
                b64 = result.get("annotated_image_base64")
                if b64:
                    st.image(base64.b64decode(b64), caption="Annotated", use_column_width=True)

                # GPS info
                gps = result.get("gps", {})
                if gps.get("latitude") and gps.get("longitude"):
                    st.info(f"📍 GPS: {gps['latitude']:.5f}, {gps['longitude']:.5f}")

                if total > 0:
                    # Metrics row
                    m1, m2, m3 = st.columns(3)
                    m1.metric("Detections", total)
                    avg_conf = sum(d["confidence"] for d in result["detections"]) / total
                    m2.metric("Avg confidence", f"{avg_conf:.2f}")
                    high = sum(1 for d in result["detections"] if d["severity_level"] == "High")
                    m3.metric("High severity", high)

                    # Detection table
                    st.markdown("#### Detection details")
                    df = pd.DataFrame(result["detections"])
                    st.dataframe(df, use_container_width=True)

                    # Severity chart
                    st.markdown("#### Severity distribution")
                    sev = df["severity_level"].value_counts()
                    st.bar_chart(sev)

                    # Save to history
                    st.session_state.history.append(
                        {"filename": result["filename"], "total": total}
                    )
                else:
                    st.info("No damage detected in this image.")
        else:
            st.info("Upload an image to begin.")

# ========================= TAB: Stats =========================
with tab_stats:
    st.subheader("Session statistics")
    stats = get_stats()
    if stats:
        hist = pd.DataFrame(stats)
        st.dataframe(hist, use_container_width=True)
    else:
        st.info("No analyses yet this session.")

# ========================= TAB: Map =========================
with tab_map:
    st.subheader("🗺️ Interactive Damage Map")
    st.info(
        "Detections with EXIF GPS coordinates are plotted automatically. "
        "Take photos with location enabled to populate this map."
    )
    # Fetch detections
    try:
        r = requests.get(f"{API_URL}/detections", timeout=3)
        dets = r.json().get("detections", [])
    except Exception:
        dets = []

    gps_dets = [d for d in dets if d.get("latitude") and d.get("longitude")]
    if gps_dets:
        map_df = pd.DataFrame(gps_dets)[["latitude", "longitude", "class_name", "severity_level"]]
        st.map(map_df, latitude="latitude", longitude="longitude", size=100)
        st.dataframe(map_df, use_container_width=True)
    else:
        st.info("No GPS-tagged detections in database yet.")

# ========================= TAB: About =========================
with tab_about:
    st.subheader("About RoadIntel AI")
    st.markdown(
        """
    **RoadIntel AI** is an end-to-end road damage detection platform:

    - **Model**: YOLOv8n fine-tuned on RDD2022 (India subset, 7,706-image full training set)
    - **Classes**: Longitudinal crack, Transverse crack, Alligator crack, Pothole
    - **Severity**: Heuristic scoring (area + confidence + class weight) — *experimental, not physically validated*
    - **Stack**: PyTorch, Ultralytics YOLO, FastAPI, Streamlit, SQLite, Plotly

    **How to use**
    1. Start the backend: `uvicorn app.backend.main:app --reload`
    2. Start this dashboard: `streamlit run app/frontend/app.py`
    3. Upload an image in the Analyze tab.

    **Note**: Severity scores are heuristic estimates from image evidence only.
    They do not measure physical depth or exact dimensions.
    """
    )
