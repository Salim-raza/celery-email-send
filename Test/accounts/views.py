from .serializers import SendEmailSerializers
from rest_framework import status 
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .tasks import send_user_mail


@api_view(["POST"])
def send_mail(request):
    serializer = SendEmailSerializers(data=request.data)
    if serializer.is_valid():
        email = serializer.validated_data.get("email")
        subject = serializer.validated_data.get("subject")
        message = serializer.validated_data.get("message")
        print('serializer data:', serializer.validated_data)

        send_user_mail.delay(email, subject, message)

        print('Email sending task has been queued.')
        return Response({"message": "E-mail send successful."}, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


