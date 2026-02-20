# chats/models.py
from django.db import models
from users.models import User

class Conversation(models.Model):
    contractor = models.ForeignKey(
        User, related_name="started_chats", on_delete=models.CASCADE
    )
    worker = models.ForeignKey(
        User, related_name="received_chats", on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)

class Message(models.Model):
    conversation = models.ForeignKey(
        Conversation, related_name="messages", on_delete=models.CASCADE
    )
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)