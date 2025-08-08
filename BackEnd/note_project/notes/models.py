from django.db import models
import uuid
from users.models import users_table

class Note(models.Model):
    note_id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=True)
    user = models.ForeignKey(users_table,on_delete=models.CASCADE,related_name='notes')
    note_title = models.CharField(max_length=200)
    note_content = models.TextField()
    last_update = models.DateTimeField(auto_now=True)
    created_on = models.DateTimeField(auto_now_add=True)
    