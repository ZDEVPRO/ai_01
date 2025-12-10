import whisper
from openai import OpenAI

API_KEY = "KEY"


def transcribe_audio(file_path):
    client = OpenAI(api_key=API_KEY)

    audio_file = open(file_path, "rb")

    transcript = client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_file,
        language="uz"
    )

    print(f"API JAVOBI: ", transcript.text)


def transcribe_audio_with_model(file_path):
    model = whisper.load_model("large-v2")
    result = model.transcribe(file_path)
    print("MODEL JAVOBI: ", result["text"])
