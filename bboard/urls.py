from django.contrib import admin
from django.urls import path
from bboard.views import home, by_rubric, BbCreateView, showLogin, add, add_and_save

app_name = 'bboard'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    # path('add/', BbCreateView.as_view(), name='add'),
    path('add/', add_and_save, name='add'),
    path('', home, name='home'),
    path('login/', showLogin, name='login'),
]