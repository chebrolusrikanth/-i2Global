from rest_framework.viewsets import ModelViewSet
from .models import Note
from .serializers import NoteSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from users.models import users_table

class NoteViewSet(ModelViewSet):
    serializer_class = NoteSerializer

    def get_queryset(self):
        user_id = self.request.session.get('user_id')
        print(user_id)
        if not user_id:
            print("User ID missing in session")
            return Note.objects.none()
        return Note.objects.filter(user_id=user_id)
        
    def perform_create(self, serializer):
        user_id = self.request.session.get('user_id')
        user = users_table.objects.get(user_id=user_id)
        serializer.save(user=user)
