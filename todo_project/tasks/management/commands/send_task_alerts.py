from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.utils.timezone import now
from tasks.models import Task

class Command(BaseCommand):
    help = "Send alert emails for overdue tasks"

    def handle(self, *args, **kwargs):
        # 🔍 STEP 1: Get ONLY tasks that need alert
        tasks = Task.objects.filter(
            completed=False,
            due_date__lt=now(),
            alert_sent=False  # 👈 prevents repeat alerts
        )

        for task in tasks:
            # 🔔 STEP 2: Send email
            send_mail(
                subject="⏰ Task Overdue Reminder",
                message=f"Your task '{task.title}' is overdue. Please complete it.",
                from_email=None,
                recipient_list=["hemanthgowdah3@gmail.com"],
                fail_silently=False,
            )
            
            # ✅ STEP 3: Mark alert as sent
            task.alert_sent = True
            task.save()

        self.stdout.write(self.style.SUCCESS(f"Alerts sent for {tasks.count()} task(s)"))
