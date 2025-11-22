from rest_framework import serializers 

class SendEmailSerializers(serializers.Serializer):
    email = serializers.EmailField()
    subject = serializers.CharField()
    message = serializers.CharField()