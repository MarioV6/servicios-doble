from rest_framework import serializers

class TelaSerializer(serializers.Serializer):
    id = serializers.IntegerField(required=False, read_only=True)
    nombre = serializers.CharField()
    precio_por_metro = serializers.FloatField()
    moneda = serializers.CharField(required=False)
    disponibilidad = serializers.BooleanField(required=False)

class ServicioCosturaSerializer(serializers.Serializer):
    id = serializers.IntegerField(required=False, read_only=True)
    nombre = serializers.CharField()
    descripcion = serializers.CharField()
    precio_base = serializers.FloatField()
    tiempo_estimado = serializers.CharField()