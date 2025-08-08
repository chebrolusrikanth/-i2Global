from django.shortcuts import render
from rest_framework.views import APIView
from .models import users_table
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password,check_password

class RegisterView(APIView):
    def post(self,request):
        data = request.data
        print(data)
        if users_table.objects.filter(user_email = data['user_email']).exists():
            return Response({"message":"User allreday existde in our database"},status=400)
        user = users_table.objects.create(
            user_name=data['user_name'],
            user_email = data['user_email'],
            password = make_password(data['password']),
        )
        return Response({"message":"user has been created"},status=201)
    

class LoginView(APIView):
    def post(self, request):
        data = request.data
        print("Login data:", data)
        try:
            user = users_table.objects.get(user_email=data['user_email'])
        except users_table.DoesNotExist:
            return Response({"message": "Invalid credentials"}, status=400)

        if check_password(data['password'], user.password):
            request.session['user_id'] = str(user.user_id)
            request.session.modified = True 
            print("Logged in user_id:", request.session['user_id'])
            return Response({"message": "Login successful"}, status=200)
        else:
            return Response({"message": "Invalid password"}, status=400)
        
class LogoutView(APIView):
    def post(self,request):
        print(request.data)
        request.session.flush()
        return Response({"message":"Logged out"})
    
