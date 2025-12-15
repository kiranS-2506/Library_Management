from rest_framework import serializers
from .models import Book,BookIssue


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class BookIssueSeralizer(serializers.ModelSerializer):
    class Meta:
        model = BookIssue
        fields = '__all__'
