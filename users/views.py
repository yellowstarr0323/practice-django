from rest_framework.views import APIView
from .serializers import UserSerializer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import User


class UsersView(APIView):

  def get(self,request):
    users = User.objects.all()
    serialzier = UserSerializer(users,many=True)
    return Response(data=serialzier.data)

  def post(self,request):
    serialzier = UserSerializer(data=request.data)

    if serialzier.is_valid():
      serialzier.save()
      return Response(serialzier.data,status=status.HTTP_201_CREATED)
    return Response(serialzier.errors,status=status.HTTP_400_BAD_REQUEST)

class UsersDetailView(APIView):

  def get(self,request,pk):
    user = get_object_or_404(User,pk=pk)
    serializer = UserSerializer(user)
    return Response(data=serializer.data)

  def put(self,request,pk):
    user = get_object_or_404(User,pk=pk)
    serializer = UserSerializer(user,data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response(data=serializer.data)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
  
  def delete(self, request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

