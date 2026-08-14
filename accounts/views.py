from django.contrib.auth import authenticate, login
from rest_framework.views import APIView
from rest_framework.response import Response

class LoginAPIView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            login(request, user)

            return Response({
                "status": True,
                "message": "Login Success",
                "role": user.role,
                "user_id": user.id
            })

        return Response({
            "status": False,
            "message": "Invalid Credentials"
        }, status=400)
        
        
        
from django.contrib.auth import logout

class LogoutAPIView(APIView):

    def post(self, request):

        logout(request)

        return Response({
            "status": True,
            "message": "Logout Success"
        })
class ProfileAPIView(APIView):

    def get(self, request):

        user = request.user

        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role
        })