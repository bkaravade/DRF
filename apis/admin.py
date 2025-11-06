from django.contrib import admin
from .models import Person, Students
from blogs.models import Blog, Comment
# Register your models here.

admin.site.register(Person)
admin.site.register(Students)
admin.site.register(Blog)
admin.site.register(Comment)