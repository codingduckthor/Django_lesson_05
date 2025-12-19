from django.contrib import admin
from django.urls import path

from testapp.views import get_comments, delete_sms

# from testapp.views import

app_name = 'testapp'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('<comments>/', get_comments, name='get_comments'),
    path('comments/<int:comment_id>/', get_comment_by_id, name='comment_detail'),
    path('delete/<int:sms_id>/', delete_sms, name='delete_sms'),
]