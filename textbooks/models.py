# mid/Jazibconcordiabook/textbooks/models.py
from django.db import models

class Textbook(models.Model):
    CONDITION_CHOICES = [
        ("like_new", "Like New"),
        ("written", "Written"),
        ("old", "Old"),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    edition = models.PositiveIntegerField(null=True, blank=True)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)  # <-- choices
    course_code = models.CharField(max_length=20)
    available = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.course_code:
            self.course_code = self.course_code.upper().strip()  # why: consistent lookups
        super().save(*args, **kwargs)

    def __str__(self):
        ed = f", {self.edition} ed." if self.edition else ""
        return f"{self.title} by {self.author}{ed} [{self.course_code}]"

