from django.shortcuts import render
from django.http import Http404, JsonResponse
from .models import Person
from .serializers import PersonSerializer, EmpSerializer
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from employee_apis.models import Emp
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework import mixins, generics, viewsets
from .pagination import CustomPages
from employee_apis.filter import EmpFilter

# Create your views here.

@api_view(['GET', 'POST'])
def person_view(request):
    if request.method == 'GET':
        peoples = Person.objects.all()
        data = PersonSerializer(peoples, many=True)   
        return Response(data.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = PersonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def personDetails_view(request, pk):
    try:
        person = Person.objects.get(pk=pk)
    except Person.DoesNotExist:
        return Response({'error': 'Person not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        data = PersonSerializer(person)
        return Response(data.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = PersonSerializer(person, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        person.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class EmployeeViewset(viewsets.ModelViewSet):
    queryset = Emp.objects.all()
    serializer_class = EmpSerializer
    pagination_class = CustomPages
    filterset_class = EmpFilter 

#  ViewSets
"""class EmployeeViewset(viewsets.ViewSet):
    def list(self, request):
        emps = Emp.objects.all()
        serializer = EmpSerializer(emps, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def create(self, request):
        serializer = EmpSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def retrieve(self, request, pk=None):
        try:
            emp = Emp.objects.get(pk=pk)
        except Emp.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EmpSerializer(emp)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def update(self, request, pk=None):
        try:
            emp = Emp.objects.get(pk=pk)
        except Emp.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EmpSerializer(emp, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, pk=None):
        try:
            emp = Emp.objects.get(pk=pk)
        except Emp.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
        emp.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)"""


# Generics
""" class Employees(generics.ListCreateAPIView):
#     queryset = Emp.objects.all()
#     serializer_class = EmpSerializer


# class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Emp.objects.all()
#     serializer_class = EmpSerializer
#     lookup_field = 'pk'
"""



#  Mixins
"""
class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Emp.objects.all()
    serializer_class = EmpSerializer

    def get(self, request):
        return self.list(request)
    
    def post(self, request):
        return self.create(request)
    
class EmployeeDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Emp.objects.all()
    serializer_class = EmpSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)
    
    def put(self, request, pk):
        return self.update(request, pk)
    
    def delete(self, request, pk):
        return self.destroy(request, pk)
    
"""

# APIVIews Class Based Views 
# class EmployeeDetail(APIView):
#     def get_object(self,request, epk):
#         try:
#             return Emp.objects.get(pk=epk)
#         except Emp.DoesNotExist:
#             return None

#     def get(self, request, epk):
#         emp = self.get_object(request, epk)
#         if emp is None:
#             return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
#         serializer = EmpSerializer(emp)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def put(self, request, epk):
#         emp = self.get_object(request, epk)
#         if emp is None:
#             return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
#         serializer = EmpSerializer(emp, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, epk):
#         emp = self.get_object(request, epk)
#         if emp is None:
#             return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)
#         emp.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# class Employees(APIView):
#     def get(self, request):
#         emps = Emp.objects.all()
#         serializer = EmpSerializer(emps, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def post(self, request):
#         ser = EmpSerializer(data=request.data)
#         if ser.is_valid():
#             ser.save()
#             return Response(ser.data, status=status.HTTP_201_CREATED)
#         return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)




class BlogView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
 

class CommentView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class BlogDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'

class CommentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = 'pk'


