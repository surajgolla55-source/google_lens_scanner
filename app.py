
import streamlit as st
from streamlit_webrtc import (
    webrtc_streamer,
    WebRtcMode
)
from ocr_engine import LiveScanner
from urllib.parse import quote_plus

st.set_page_config(
    page_title="Smart Lens Scanner",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Smart Lens Scanner")

st.write(
    "Scan text using your camera "
    "and search it instantly."
)

st.sidebar.title("Scanner Settings")

st.sidebar.info(
    "Point your camera at clear printed text."
)

left, right = st.columns(2)

with left:

    st.subheader("📷 Live Camera")

    ctx = webrtc_streamer(
        key="lens-scanner",
        mode=WebRtcMode.SENDRECV,
        video_processor_factory=LiveScanner,
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True
    )

with right:

    st.subheader("📝 Detected Text")

    @st.fragment(run_every=1)
    def show_results():

        if ctx.video_processor:

            detected = (
                ctx.video_processor.get_text()
            )

            if detected:

                st.write("Recognized text:")

                selected = st.multiselect(
                    "Select text to search",
                    options=detected
                )

                if selected:

                    query = " ".join(selected)

                    search_url = (
                        "https://www.google.com/search?q="
                        + quote_plus(query)
                    )

                    st.link_button(
                        "🔍 Search on Google",
                        search_url
                    )

                st.text_area(
                    "All extracted text",
                    value="\n".join(detected),
                    height=200
                )

            else:

                st.info(
                    "Waiting for text detection..."
                )

        else:

            st.warning(
                "Start your camera to scan text."
            )

    show_results()

st.divider()

st.caption(
    "Powered by Python, Streamlit, OpenCV and EasyOCR"
)
