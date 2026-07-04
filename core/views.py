import random
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Avg

from .models import Category, Question, Submission


class CategoryQuestionView(LoginRequiredMixin, View):

    def get(self, request, pk):

        category = get_object_or_404(Category, pk=pk)

        answered_ids = Submission.objects.filter(
            user=request.user
        ).values_list("question_id", flat=True)

        questions = Question.objects.filter(
            category=category
        ).exclude(id__in=answered_ids)

        if not questions.exists():
            return render(request, "core/no_questions.html", {"category": category})

        question = random.choice(list(questions))

        return render(request, "core/question.html", {
            "category": category,
            "question": question
        })

    def post(self, request, pk):

        category = get_object_or_404(Category, pk=pk)

        question = get_object_or_404(
            Question,
            id=request.POST.get("question_id")
        )

        submission = Submission.objects.create(
            user=request.user,
            question=question,
            user_answer=request.POST.get("answer"),
            confidence=request.POST.get("confidence"),
            is_correct=False
        )

        return redirect("result", submission_id=submission.id)


class ResultView(LoginRequiredMixin, View):

    def get(self, request, submission_id):

        submission = get_object_or_404(Submission, id=submission_id)

        return render(request, "core/result.html", {
            "submission": submission,
            "question": submission.question
        })

class CategoryListView(LoginRequiredMixin, View):

    def get(self, request):

        categories = Category.objects.all()

        return render(request, "core/category_list.html", {
            "categories": categories
        })

class DashboardView(LoginRequiredMixin, View):

    def get(self, request):

        submissions = Submission.objects.filter(user=request.user)

        total = submissions.count()
        avg_confidence = submissions.aggregate(avg=Avg("confidence"))["avg"]

        categories = Category.objects.all()

        return render(request, "core/dashboard.html", {
            "total": total,
            "avg_confidence": avg_confidence,
            "categories": categories,
        })