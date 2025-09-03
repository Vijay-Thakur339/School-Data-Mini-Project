
from django.urls import path
from .views import add_school,show_schools

urlpatterns = [
   path('',add_school,name='add-school'),
   path('showSchool',show_schools,name='show-school')
]
