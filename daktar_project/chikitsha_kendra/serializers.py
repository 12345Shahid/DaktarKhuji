from rest_framework import serializers
from .models import Ustad, Bechara, Milone

# Serializers for our weird models
class UstadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ustad
        fields = '__all__'

class BecharaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bechara
        fields = '__all__'

class MiloneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Milone
        fields = '__all__'
