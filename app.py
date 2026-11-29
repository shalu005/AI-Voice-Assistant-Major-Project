
import os
import streamlit as st
import whisper
from google import genai
from streamlit_mic_recorder import mic_recorder
from gtts import gTTS
from io import BytesIO

st.title("AI Voice Assistant 🎙️")
st.write("Speak or type your question!")

api_key = os.environ.get("GEMINI_AI")

if not api_key:
    st.error("Gemini API key is missing.")
    st.stop()

@st.cache_resource
def load_whisper():
    return whisper.load_model("tiny")

model = load_whisper()

if "history" not in st.session_state:
    st.session_state.history = []

if "voice_question" not in st.session_state:
    st.session_state.voice_question = ""

st.subheader("Speak your question")

audio = mic_recorder(
    start_prompt="🎤 Start Recording",
    stop_prompt="⏹️ Stop Recording",
    key="voice_recorder"
)

if audio:
    with open("voice_input.wav", "wb") as f:
        f.write(audio["bytes"])

    with st.spinner("Converting speech into text..."):
        result = model.transcribe("voice_input.wav")
        st.session_state.voice_question = result["text"].strip()

    st.write("Recognized speech:", st.session_state.voice_question)

user_input = st.text_input(
    "Enter your question:",
    key="question_input",
    value=st.session_state.voice_question
)

if st.button("Ask Assistant"):
    if user_input:
        try:
            client = genai.Client(api_key=api_key)

            conversation = ""
            for item in st.session_state.history:
                conversation += f"{item['role']}: {item['text']}\n"

            with st.spinner("Thinking..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation + f"User: {user_input}"
                )

                ai_reply = response.text

                st.session_state.history.append({
                    "role": "User",
                    "text": user_input
                })

                st.session_state.history.append({
                    "role": "Assistant",
                    "text": ai_reply
                })

            st.write("**Assistant:**", ai_reply)

            # Convert AI answer into speech
            with st.spinner("Generating voice..."):
                speech = gTTS(text=ai_reply, lang="en")
                audio_buffer = BytesIO()
                speech.write_to_fp(audio_buffer)
                audio_buffer.seek(0)

            st.audio(audio_buffer, format="audio/mp3", autoplay=True)

        except Exception as e:
            st.error("Something went wrong. Please try again.")
            print(e)

st.subheader("Conversation History")

for item in st.session_state.history:
    st.write(f"**{item['role']}:** {item['text']}")
