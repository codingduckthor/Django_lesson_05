from django.urls import path
from django.views.generic import CreateView

from bboard.models import Bb
from bboard.views import (index, by_rubric, BbCreateView,
                          add, add_and_save,
                          BbRubricBbsView, BbDetailView, BbEditView, BbDeleteView, user_login, user_logout, api_rubrics,
                          api_rubric_detail)

app_name = 'bboard'

urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),

    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),

    path('edit/<int:pk>/', BbEditView.as_view(), name='edit'),

    path('delete/<int:pk>/', BbDeleteView.as_view(), name='delete'),

    path('', index, name='index'),

    path("login/", user_login, name="login"),

    path("logout/", user_logout, name="logout"),

    path('api/v1/rubrics/<int:pk>/', api_rubric_detail),

    path('api/v1/rubrics/', api_rubrics)
]