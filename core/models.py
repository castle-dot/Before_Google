from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Question(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    question_text = models.TextField()
    correct_answer = models.TextField()
    explanation = models.TextField()

    interesting_fact = models.TextField(blank=True)

    def __str__(self):
        return self.question_text[:60]


class Submission(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    user_answer = models.TextField()

    confidence = models.IntegerField()  # (we'll improve this later)

    is_correct = models.BooleanField(default=False)

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.question.id}"