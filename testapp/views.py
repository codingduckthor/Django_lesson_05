from django.shortcuts import render, redirect, get_object_or_404
from .models import SMS

def get_comments(request):
    return render(request, 'comments.html')

def delete_sms(sms_id):
    sms = get_object_or_404(SMS, pk=sms_id)
    sms.delete()
    return redirect('testapp:get_comments')
