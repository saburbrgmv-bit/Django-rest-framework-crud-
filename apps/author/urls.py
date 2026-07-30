from django.urls import path
from .views import *

urlpatterns = [
  path('author/', all_authors),
  path('author/create/', create_author),
  path('author/update/<int:id>/', put_author),
  path('author/delete/<int:id>/', delete_author),
]