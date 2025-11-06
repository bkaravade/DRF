from django.urls import include, path
from django.contrib import admin
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'v1/employee', views.EmployeeViewset, basename='employee')
# router.register(r'v1/employee/(?P<pk>\d+)', views.EmployeeDetail, basename='employee-detail')

urlpatterns = [
    path("v1/person/", views.person_view, name="sample"),   
    path("v1/person/<int:pk>", views.personDetails_view, name="more_details"),

    # path("v1/employee/", views.Employees.as_view()),   
    # path("v1/employee/<int:pk>", views.EmployeeDetail.as_view()),  
    #
   path("", include(router.urls)),
   path("v1/blogs/", views.BlogView.as_view(), name="blogs"),
   path("v1/comments/", views.CommentView.as_view(), name="comments"),


    path("v1/blogs/<int:pk>", views.BlogDetail.as_view()),
    path("v1/comments/<int:pk>", views.CommentDetail.as_view()),

]