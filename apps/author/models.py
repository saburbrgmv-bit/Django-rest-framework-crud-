from django.db import models

class Author(models.Model):
  full_name = models .CharField(max_length=250)
  age = models.IntegerField()
  bio = models.TextField()
  create_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.full_name