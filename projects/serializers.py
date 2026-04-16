from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'title', 'description', 'technology', 'created_at')
        read_only_fields = ('created_at',)

    # Esto es una validación personalizada
    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("El título es muy corto, pon al menos 3 letras.")
        return value