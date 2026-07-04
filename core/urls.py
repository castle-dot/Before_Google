from django.urls import path
from .views import CategoryListView, CategoryQuestionView, DashboardView, ResultView

urlpatterns = [
    path("category/<int:pk>/", CategoryQuestionView.as_view(), name="category_question"),
    path("result/<int:submission_id>/", ResultView.as_view(), name="result"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("", CategoryListView.as_view(), name="home"),
]