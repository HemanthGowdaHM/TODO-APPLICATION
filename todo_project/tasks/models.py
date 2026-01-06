from django.db import models

# Create your models here.
class Task(models.Model):
    PRIORITY_CHOICE = [
        ('Low','Low'),
        ('Medium','Medium'),
        ('High','High'),
    ]
    
    title = models.CharField(max_length=200)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICE)
    due_date = models.DateTimeField()
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)
    alert_sent = models.BooleanField(default=False)

    
    
    def __str__(self):
        return self.title