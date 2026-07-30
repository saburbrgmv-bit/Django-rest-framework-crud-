from rest_framework import serializers
from .models import Author

class AuthorSerializers(serializers.ModelSerializer):
  class Meta:
    model = Author
    fields = ['id', 'full_name', 'age', 'bio']
    read_only_fields = ['create_at']