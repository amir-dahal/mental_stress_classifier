from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

import joblib
import os

from .questions import QUESTIONS
from .models import StressResult
from .forms import RegisterForm


# load ML model
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "ml", "stress_model.pkl")

model = joblib.load(MODEL_PATH)


# HOME
@login_required
def home(request):
    return render(request, "stress_app/home.html")


# QUESTIONNAIRE
@login_required
def questionnaire(request):

    if request.method == "POST":

        user_inputs = []

        for q in QUESTIONS:
            value = request.POST.get(q["field"])
            user_inputs.append(int(value))

        prediction = model.predict([user_inputs])[0]

        reverse_map = {0: 2, 1: 1, 2: 0}
        final_prediction = reverse_map[prediction]

        stress_map = {
            0: "Low Stress",
            1: "Moderate Stress",
            2: "High Stress"
        }

        suggestions = {
            0: "Maintain healthy habits",
            1: "Try relaxation",
            2: "Take rest"
        }

        result_text = stress_map[final_prediction]
        suggestion_text = suggestions[final_prediction]

        # save to database
        StressResult.objects.create(
            user=request.user,
            stress_level=result_text,
            suggestion=suggestion_text
        )

        context = {
            "result": result_text,
            "suggestion": suggestion_text
        }

        return render(
            request,
            "stress_app/result.html",
            context
        )

    return render(
        request,
        "stress_app/questionnaire.html",
        {"questions": QUESTIONS}
    )


# REGISTER
def register_view(request):

    form = RegisterForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("stress_app:home")

    return render(
        request,
        "stress_app/register.html",
        {"form": form}
    )


# LOGIN
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("stress_app:home")

    return render(
        request, "stress_app/login.html"
    )


# LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect("stress_app:login")


# HISTORY
@login_required
def history_view(request):

    results = StressResult.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "stress_app/history.html",
        {"results": results}
    )