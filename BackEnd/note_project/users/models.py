from django.db import models
import uuid

class users_table(models.Model):
    user_id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    user_name = models.CharField(max_length=200)
    user_email = models.CharField(unique=True,max_length=200)
    password = models.CharField(max_length=200)
    last_update = models.DateTimeField(auto_now=True)
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name

