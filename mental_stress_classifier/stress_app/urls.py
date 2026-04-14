from django.urls import path
from . import views

app_name = "stress_app"

urlpatterns = [

    path("", views.home, name="home"),

    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),

    path("questionnaire/", views.questionnaire, name="questionnaire"),
    path("history/", views.history_view, name="history"),

]


