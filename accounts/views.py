from django.contrib.auth import authenticate, login, logout, get_user_model
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

User = get_user_model()


class LoginAPIView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        email = request.data.get("username")
        password = request.data.get("password")

        if not email or not password:
            return Response(
                {
                    "status": False,
                    "message": "Email and Password are required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {
                    "status": False,
                    "message": "Invalid Credentials"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(
            username=user_obj.username,
            password=password
        )

        if user:
            login(request, user)

            return Response({
                "status": True,
                "message": "Login Success",
                "user_id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                "is_superuser": user.is_superuser,
            })

        return Response(
            {
                "status": False,
                "message": "Invalid Credentials"
            },
            status=status.HTTP_400_BAD_REQUEST
        )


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
            "role": user.role,
            "is_superuser": user.is_superuser,
        })