import os
from gtts import gTTS
from django.conf import settings
import openai
import uuid


def generate_recipe(food):

    try:
        openai.api_key = settings.OPENAI_API_KEY

        prompt = f"Give ingredients and steps for cooking {food}"

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )

        text = response['choices'][0]['message']['content']

        ingredients = []
        steps = []

        lines = text.split("\n")

        for line in lines:
            if "ingredient" in line.lower():
                ingredients.append(line)
            elif line.strip().startswith(tuple(str(i) for i in range(1,10))):
                steps.append(line)

        return {
            "ingredients": ingredients,
            "steps": steps
        }

    except Exception:

        return {
            "ingredients": [
                "2 cups flour",
                "1 cup water",
                "1 tsp salt"
            ],
            "steps": [
                "Mix all ingredients",
                "Cook on medium heat",
                "Serve hot"
            ]
        }


def text_to_audio(text):

    filename = f"{uuid.uuid4()}.mp3"

    audio_path = os.path.join(settings.MEDIA_ROOT, "audio", filename)

    tts = gTTS(text)
    tts.save(audio_path)

    return f"/media/audio/{filename}"