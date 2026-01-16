from django.urls import path

from bboard.views import (
    IndexView,
    BbCreateView,
    BbRubricBbsView,
    BbDetailView,
    BbEditView,
    BbDeleteView,
    add_img
)

app_name = 'bboard'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),

    path('add/', BbCreateView.as_view(), name='add'),

    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),

    path('edit/<int:pk>/', BbEditView.as_view(), name='edit'),

    path('delete/<int:pk>/', BbDeleteView.as_view(), name='delete'),

    path('addimg/', add_img, name='add_img'),
]
