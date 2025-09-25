from django.contrib import admin
from configapp.models import *
from configapp.models.auth_student import Student
from configapp.models.auth_teacher import Teacher
from configapp.models.auth_user import User

admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(User)