from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from .serializers import UserRegisterSerializer, UserAuthSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token


@api_view(['POST'])
def authorization_api_view(request):
    # step 0: Validation
    serializer = UserAuthSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # step 1: Receive data
    username = serializer.validated_data['username']
    password = serializer.validated_data['password']

    # step 2: Authentication
    user = authenticate(username=username, password=password)

    # step 3: if user exists return key / error
    if user is not None:
        try:
            token = Token.objects.get(user=user)
        except Token.DoesNotExist:
            token = Token.objects.create(user=user)
        return Response(data={'key': token.key})
    return Response(status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
def registration_api_view(request):
    # step 0: Validation
    serializer = UserRegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    # step 1: Receive data
    username = serializer.validated_data['username']
    password = serializer.validated_data['password']

    # step 2: Create user
    user = User.objects.create_user(
        username=username,
        password=password,
        is_active=False
    )
    # create code (6-symbol) -> user
    # step 3: Return response
    return Response(status=status.HTTP_201_CREATED,
                    data={'user_id': user.id})
