from django.shortcuts import render
from .utils import generate_recipe, text_to_audio


def index(request):
    return render(request, "index.html")


def generate(request):

    if request.method == "POST":

        food = request.POST.get("food")

        if not food:
            return render(request, "index.html", {"error": "Please enter a food name"})

        recipe = generate_recipe(food)

        steps_text = " ".join(recipe["steps"])

        audio_file = text_to_audio(steps_text)

        context = {
            "food": food,
            "ingredients": recipe["ingredients"],
            "steps": recipe["steps"],
            "audio": audio_file
        }

        return render(request, "result.html", context)

    return render(request, "index.html")