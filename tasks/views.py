from django.shortcuts import render

from datetime import date

from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend

from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from .models import Task
from .serializers import TaskSerializer
from .parser import parse_task_text
from .services import (
    get_idempotency_response,
    save_idempotency_response,
    build_subtasks
)


class TaskViewSet(viewsets.ModelViewSet):

    queryset = Task.objects.all().order_by('-created_at')
    serializer_class = TaskSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    filterset_fields = ['completed', 'priority', 'parent']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'due_date', 'priority', 'title']
    ordering = ['-created_at']

    def create(self, request, *args, **kwargs):
        key = request.headers.get("Idempotency-Key")

        body_hash = get_idempotency_response(
            key, request.data
        )

        if isinstance(body_hash, dict):
            return Response(body_hash, status=status.HTTP_201_CREATED)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        task = serializer.save()
        response_data = self.get_serializer(task).data

        save_idempotency_response(
            key, body_hash, response_data
        )

        return Response(
            response_data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=['post'], url_path='from-text')
    def from_text(self, request):

        key = request.headers.get("Idempotency-Key")

        body_hash = get_idempotency_response(
            key, request.data
        )

        if isinstance(body_hash, dict):
            return Response(body_hash, status=status.HTTP_201_CREATED)

        text = request.data.get("text")

        if not isinstance(text, str) or not text.strip():
            raise ValidationError({
                "text": "A non-empty text field is required."
            })

        try:
            parsed_data = parse_task_text(text, date.today())
        except ValueError as exc:
            raise ValidationError({"text": str(exc)})

        serializer = self.get_serializer(data=parsed_data)
        serializer.is_valid(raise_exception=True)

        task = serializer.save()
        response_data = self.get_serializer(task).data

        save_idempotency_response(
            key, body_hash, response_data
        )

        return Response(
            response_data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=['post'], url_path='breakdown')
    def breakdown(self, request, pk=None):

        parent = self.get_object()

        key = request.headers.get("Idempotency-Key")
        request_data = {
            "parent_id": parent.pk,
            "body": request.data
        }

        body_hash = get_idempotency_response(
            key, request_data
        )

        if isinstance(body_hash, dict):
            return Response(body_hash, status=status.HTTP_201_CREATED)

        subtasks_data = build_subtasks(parent.title)

        serializers = [
            TaskSerializer(
                data={**item, "parent": parent.pk},
                context=self.get_serializer_context()
            )
            for item in subtasks_data
        ]

        # Validate all subtasks before saving any.
        for serializer in serializers:
            serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            created = [
                serializer.save()
                for serializer in serializers
            ]

        response_data = TaskSerializer(
            created, many=True
        ).data

        save_idempotency_response(
            key, body_hash, response_data
        )

        return Response(
            response_data,
            status=status.HTTP_201_CREATED
        )

# Create your views here.
