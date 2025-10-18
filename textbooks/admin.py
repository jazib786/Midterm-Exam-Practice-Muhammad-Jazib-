from django.contrib import admin
from .models import Textbook

@admin.register(Textbook)
class TextbookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "edition", "condition", "course_code", "available")
    list_filter = ("available", "condition", "course_code")
    search_fields = ("title", "author", "course_code")
