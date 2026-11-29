# AI-Voice-Assistant-Major-Project
# AI Voice Assistant – Thinks + Talks

## Project Overview
The AI Voice Assistant is an intelligent voice-based application that listens to user questions, converts speech into text, generates responses using an AI model, and speaks the answers aloud.

The application is developed using Python, Whisper, Gemini API, gTTS and Streamlit.

## Objectives
- To recognize user voice input.
- To convert speech into text.
- To generate intelligent responses using AI.
- To maintain conversation context and memory.
- To convert text responses into speech.
- To provide a simple and interactive user interface.

## Features
- Voice input through microphone.
- Speech-to-text conversion using Whisper.
- AI-powered responses using Gemini.
- Conversation memory.
- Text-to-speech using gTTS.
- Streamlit-based user interface.

## Dataset Details

**Dataset Name:** Speech and Conversational Dataset

**Dataset Source:** Open speech and dialogue datasets

**Dataset Location:** Open repositories

**Dataset Links:**
1. [Mozilla Common Voice Dataset](https://www.kaggle.com/datasets/mozillaorg/common-voice)
2. [SNIPS Intent Detection Dataset](https://www.kaggle.com/datasets/stanfordnlp/snips-intent-detection-dataset)

These datasets are reference resources for speech and conversational AI. They were not directly used to train the current implementation.

## Tools and Technologies
- Python
- Google Colab
- Whisper – Speech-to-Text
- Gemini API – AI response generation
- gTTS – Text-to-Speech
- Streamlit – User Interface

## System Workflow
1. User provides voice input through the microphone.
2. Whisper converts the recorded speech into text.
3. The recognized text is sent to Gemini.
4. Gemini generates an intelligent response.
5. Conversation memory maintains previous questions and answers.
6. gTTS converts the response into speech.
7. The assistant displays and speaks the answer.

## Reference Links
- [Voice Assistant – GitHub](https://github.com/jarvisai/jarvis)
- [Speech Recognition – Whisper](https://github.com/openai/whisper)
- [Conversational AI – Rasa](https://github.com/RasaHQ/rasa)

## Project Files
- `app.py` – Streamlit application.
- `AI_Voice_Assistant_Major_Project.ipynb` – Google Colab notebook.
- `README.md` – Project documentation.

## Conclusion
The AI Voice Assistant successfully integrates speech recognition, AI-based response generation, conversation memory and speech synthesis to provide an interactive voice-based conversational experience.
