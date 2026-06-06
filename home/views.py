from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        mail = request.POST.get('mail')
        a = request.POST.get('a')
        
        sub = "Sorry for inconvenience"
        body = f"Dear {name},\n\nSorry from our side.\nOur team is going with your complaint: {a}\nWe will reach you out in 24 hours.\n\nThanks\nTeam"
        sender_mail = settings.EMAIL_HOST_USER
        receiver = [mail]
        
        try:
            send_mail(sub, body, sender_mail, receiver, fail_silently=False)
            messages.success(request, "Mail sent successfully!")
        except Exception as e:
            messages.error(request, f"Mail not sent. Error: {str(e)}")
    
    return render(request, 'index.html')

