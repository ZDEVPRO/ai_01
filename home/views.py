import time

from django.shortcuts import render, redirect
from home.utils import transcribe_audio
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import tempfile
from home.utils import transcribe_audio, transcribe_audio_with_model


def index(request):
    return render(request, 'index.html')


@csrf_exempt
def get_audio(request):
    if request.method == "POST":
        audio_file = request.FILES.get("audio")

        if audio_file:
            print("Audio fayl keldi!")

            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                for chunk in audio_file.chunks():
                    tmp_file.write(chunk)
                tmp_file_path = tmp_file.name

            transcribe_audio(tmp_file_path)
            # time.sleep(1)
            # transcribe_audio_with_model(tmp_file_path)

        return JsonResponse({"status": "success"})
