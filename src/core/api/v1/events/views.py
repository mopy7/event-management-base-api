from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, mixins
from .serializers import RegisterSerializer, EventSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from events.models import Event
from rest_framework.permissions import IsAuthenticated, AllowAny
from .permissions import IsOwner

class RegisterView(APIView):
  def post(self, request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response({'message': "User registered successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
  def post(self, request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is None:
      return Response({"error": "Invalid username or password"}, status=status.HTTP_400_BAD_REQUEST)
    
    token, created = Token.objects.get_or_create(user=user)

    return Response({"token": token.key})
  
class EventListCreateView(generics.GenericAPIView, mixins.ListModelMixin, mixins.CreateModelMixin):
  queryset = Event.objects.all()
  serializer_class = EventSerializer

  def get_permissions(self):
    if self.request.method == 'GET':
      return [AllowAny()]
    return [IsAuthenticated()]
  
  def perform_create(self, serializer):
    serializer.save(owner=self.request.user)

  def get(self, requset):
    return self.list(requset)
  
  def post(self, request):
    return self.create(request)
  
class EventDetailView(generics.GenericAPIView, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin):
  queryset = Event.objects.all()
  serializer_class = EventSerializer

  def get_permissions(self):
    if self.request.method == 'GET':
      return [AllowAny()]
    return [IsAuthenticated(), IsOwner()]

  def get(self, request, pk):
    return self.retrieve(request, pk)
  
  def put(self, request, pk):
    return self.update(request, pk)
  
  def patch(self, request, pk):
    return self.partial_update(request, pk)
  
  def delete(self, request, pk):
    return self.destroy(request, pk)  