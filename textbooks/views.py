# mid/Jazibconcordiabook/textbooks/views.py
from django.shortcuts import render
from .models import Textbook

def list_textbooks(request, course_code: str):
    code = (course_code or "").upper().strip()
    qs = (Textbook.objects
          .filter(course_code=code, available=True)
          .order_by("title", "author"))

    # why: template should not depend on model 'choices' being defined
    textbooks = []
    for t in qs:
        label = getattr(t, "get_condition_display", None)
        label = label() if callable(label) else (t.condition or "")
        textbooks.append({
            "title": t.title,
            "author": t.author,
            "edition": t.edition,
            "course_code": t.course_code,
            "condition_label": label,
        })

    return render(request, "textbooks/list.html", {
        "course_code": code,
        "textbooks": textbooks,
    })
