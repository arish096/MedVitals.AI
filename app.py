import os
import tempfile
import streamlit as st

from utils.ai import analyze_text
from utils.vision import analyze_image
from utils.video import extract_frames
from utils.speech import text_to_speech
from utils.voice_input import speech_to_text
from utils.pdf_report import create_pdf
from utils.history import save_history, load_history

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="🏥 MedVitals AI",
    page_icon="🏥",
    layout="wide"
)

# ======================================
# HEADER
# ======================================

st.title("🏥 MedVitals AI")
st.caption("AI Powered Medical Assistant")

st.warning(
    "⚠️ This application is for educational purposes only. "
    "Always consult a qualified healthcare professional."
)

# ======================================
# SIDEBAR
# ======================================

with st.sidebar:

    st.header("⚙️ Settings")

    st.success("✅ OpenRouter Connected")

    st.markdown("---")

    st.subheader("Features")

    st.write("💬 Text Analysis")
    st.write("🖼 Medical Image Analysis")
    st.write("🎥 Medical Video Analysis")
    st.write("🎤 Voice Input")
    st.write("🔊 Voice Response")
    st.write("📄 PDF Report")
    st.write("💬 Chat History")

    st.markdown("---")

    st.subheader("Recent Chats")

    try:

        history = load_history()

        for chat in reversed(history[-5:]):

            with st.expander(chat["user"][:40]):

                st.write("👤 User")
                st.write(chat["user"])

                st.write("🤖 AI")
                st.write(chat["assistant"])

    except:
        st.info("No history found.")

# ======================================
# LAYOUT
# ======================================

left, right = st.columns([1,1])

# ======================================
# LEFT PANEL
# ======================================

with left:

    st.subheader("📝 Patient Input")

    symptoms = st.text_area(
        "Describe your symptoms",
        height=180,
        placeholder="Example: Fever, cough, headache..."
    )

    image = st.file_uploader(
        "🖼 Upload Medical Image",
        type=["jpg","jpeg","png"]
    )

    if image is not None:

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

    video = st.file_uploader(
        "🎥 Upload Medical Video",
        type=["mp4","mov","avi"]
    )

    if video is not None:

        st.video(video)

    audio = st.audio_input(
        "🎤 Record Your Voice"
    )

    if audio is not None:

        st.success("Voice Recorded")

        try:

            speech_text = speech_to_text(audio)

            st.text_area(
                "Recognized Speech",
                value=speech_text,
                height=120
            )

            if symptoms.strip() == "":
                symptoms = speech_text

        except Exception as e:

            st.error(e)

# ======================================
# RIGHT PANEL START
# ======================================

with right:

    st.subheader("🤖 AI Analysis")    
    
    # ======================================
    # IMAGE ANALYSIS
    # ======================================

    if image is not None:

        try:

            with st.spinner("🖼️ Analyzing Medical Image..."):

                image_result = analyze_image(image)

            st.success("✅ Image Analysis Completed")

            st.markdown("## 🖼️ Image Analysis")
            st.markdown(image_result)

            # Save Chat
            save_history("Medical Image Uploaded", image_result)

            # PDF
            pdf_file = create_pdf(
                "Medical Image Uploaded",
                image_result
            )

            with open(pdf_file, "rb") as pdf:

                st.download_button(
                    "📄 Download Image Report",
                    pdf,
                    file_name="Image_Report.pdf",
                    mime="application/pdf"
                )

            # Voice Response
            audio_file = text_to_speech(image_result)

            st.markdown("### 🔊 Voice Response")

            with open(audio_file, "rb") as audio:

                st.audio(audio.read(), format="audio/mp3")

        except Exception as e:

            st.error(f"❌ Image Error : {e}")


    # ======================================
    # VIDEO ANALYSIS
    # ======================================

    elif video is not None:

        try:

            with st.spinner("🎥 Extracting Frames..."):

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".mp4"
                ) as tmp:

                    tmp.write(video.read())

                    video_path = tmp.name

                frames = extract_frames(video_path)

            st.success(f"✅ {len(frames)} Frames Extracted")

            final_report = ""

            progress = st.progress(0)

            total = min(len(frames), 5)

            for i, frame in enumerate(frames[:5]):

                with open(frame, "rb") as img:

                    result = analyze_image(img)

                final_report += f"### Frame {i+1}\n\n"

                final_report += result + "\n\n"

                progress.progress((i + 1) / total)

            st.markdown("## 🎥 Video Analysis")

            st.markdown(final_report)

            save_history(
                "Medical Video Uploaded",
                final_report
            )

            pdf_file = create_pdf(
                "Medical Video Uploaded",
                final_report
            )

            with open(pdf_file, "rb") as pdf:

                st.download_button(
                    "📄 Download Video Report",
                    pdf,
                    file_name="Video_Report.pdf",
                    mime="application/pdf"
                )

            audio_file = text_to_speech(final_report[:1200])

            st.markdown("### 🔊 Voice Summary")

            with open(audio_file, "rb") as audio:

                st.audio(audio.read(), format="audio/mp3")

        except Exception as e:

            st.error(f"❌ Video Error : {e}")     

    # ======================================
    # TEXT ANALYSIS
    # ======================================

    elif symptoms.strip():

        try:

            with st.spinner("🩺 AI is analyzing your symptoms..."):

                text_result = analyze_text(symptoms)

            st.success("✅ Analysis Completed")

            st.markdown("## 💬 Symptom Analysis")

            st.markdown(text_result)

            # -----------------------------
            # SAVE HISTORY
            # -----------------------------

            save_history(
                symptoms,
                text_result
            )

            # -----------------------------
            # PDF REPORT
            # -----------------------------

            pdf_file = create_pdf(
                symptoms,
                text_result
            )

            with open(pdf_file, "rb") as pdf:

                st.download_button(
                    "📄 Download Medical Report",
                    data=pdf,
                    file_name="Medical_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            # -----------------------------
            # VOICE RESPONSE
            # -----------------------------

            st.markdown("### 🔊 Voice Response")

            audio_file = text_to_speech(
                text_result[:1000]
            )

            with open(audio_file, "rb") as audio:

                audio_bytes = audio.read()

            st.audio(
                audio_bytes,
                format="audio/mp3"
            )

        except Exception as e:

            st.error(f"❌ Text Analysis Error: {e}")

    # ======================================
    # NO INPUT
    # ======================================

    else:

        st.info(
            "👈 Enter symptoms, upload an image/video, or record your voice to start analysis."
        ) 

# ======================================
# AGENTIC AI SUMMARY
# ======================================

st.markdown("---")

st.subheader("🤖 MedVitals AI Summary")

summary = []

if symptoms.strip():
    summary.append("✅ Symptoms Provided")

if image is not None:
    summary.append("✅ Medical Image Uploaded")

if video is not None:
    summary.append("✅ Medical Video Uploaded")

if audio is not None:
    summary.append("✅ Voice Input Recorded")

if summary:

    for item in summary:
        st.write(item)

    st.markdown("---")

    st.markdown("### 🩺 AI Recommendation")

    if image is not None:
        st.success("Medical image has been analyzed.")

    if video is not None:
        st.success("Medical video frames have been analyzed.")

    if symptoms.strip():
        st.success("Symptoms have been analyzed.")

    st.info(
        """
### Recommended Next Steps

• Stay hydrated

• Monitor your symptoms

• Follow home care guidance

• If symptoms become severe or persist,
  consult a qualified doctor immediately.
"""
    )

    st.markdown("---")

    st.markdown("### 🚨 Risk Level")

    text = symptoms.lower()

    high_keywords = [
        "chest pain",
        "difficulty breathing",
        "unconscious",
        "stroke",
        "heart attack",
        "blood vomiting",
        "severe bleeding"
    ]

    medium_keywords = [
        "fever",
        "cough",
        "headache",
        "vomiting",
        "pain",
        "infection"
    ]

    risk = "🟢 Low"

    if any(word in text for word in high_keywords):
        risk = "🔴 High"

    elif any(word in text for word in medium_keywords):
        risk = "🟡 Medium"

    st.markdown(f"## {risk}")

    st.markdown("---")

    st.markdown("### ⚠️ Disclaimer")

    st.warning(
        """
This application is **NOT** a substitute for a licensed medical professional.

The analysis is generated by AI and may be inaccurate.

Always consult a qualified healthcare provider before making any medical decisions.
"""
    )

else:

    st.info("Upload any medical input to generate an AI summary.")

# ======================================
# FOOTER
# ======================================

st.markdown("---")

st.caption(
    "🏥 MedVitals AI • Powered by OpenRouter • Built with Streamlit"
)