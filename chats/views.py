from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Conversation
from .serializers import ConversationSerializer
from users.models import User

class StartConversationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        worker_id = request.data.get("worker_id")

        if not worker_id:
            return Response({"error": "worker_id is required"}, status=400)

        contractor = request.user

        worker = User.objects.filter(id=worker_id, role="worker").first()
        if not worker:
            return Response({"error": "Worker not found"}, status=404)

        if worker.id == contractor.id:
            return Response({"error": "Invalid worker"}, status=400)

        conversation, created = Conversation.objects.get_or_create(
            contractor=contractor,
            worker=worker,
        )

        serializer = ConversationSerializer(conversation)
        return Response(serializer.data)