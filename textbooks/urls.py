# mid/Jazibconcordiabook/textbooks/urls.py
from django.urls import path
from .views import list_textbooks

urlpatterns = [
    path("<str:course_code>", list_textbooks, name="textbook-list"),
]

