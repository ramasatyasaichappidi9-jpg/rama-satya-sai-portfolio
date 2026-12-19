from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

def home(request):
    return render(request, "portfolio/home.html")

@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    sender_email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message = request.POST.get("message", "").strip()

    if not all([name, sender_email, subject, message]):
        messages.error(request, "Please complete every field before sending.")
        return redirect("home#contact")

    if len(name) > 120 or len(sender_email) > 254 or len(subject) > 180 or len(message) > 5000:
        messages.error(request, "One or more fields are too long. Please shorten your message.")
        return redirect("/#contact")

    try:
        send_mail(
            subject=f"[Portfolio Contact] {subject}",
            message=f"From: {name}\nEmail: {sender_email}\n\n{message}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_RECEIVER],
            fail_silently=False,
            reply_to=[sender_email],
        )
        messages.success(request, "Your message was sent successfully. Thank you for reaching out!")
    except Exception:
        messages.error(request, "Your message could not be sent right now. Please email me directly instead.")
    return redirect("/#contact")
