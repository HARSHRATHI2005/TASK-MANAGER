
from datetime import date, timedelta

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class TaskAPITests(APITestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title="Learn Django",
            description="Learn Django REST Framework",
            priority="high"
        )

    def test_list_tasks(self):
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_task(self):
        data = {
            "title": "Learn Python",
            "description": "Practice Python programming",
            "priority": "medium",
            "completed": False
        }
        response = self.client.post(
            "/api/tasks/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_retrieve_task(self):
        response = self.client.get(
            f"/api/tasks/{self.task.id}/"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_update_task(self):
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/",
            {"title": "Updated Django Task"},
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_task(self):
        response = self.client.delete(
            f"/api/tasks/{self.task.id}/"
        )
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_invalid_priority(self):
        data = {
            "title": "Invalid Task",
            "description": "Testing invalid priority",
            "priority": "urgent"
        }
        response = self.client.post(
            "/api/tasks/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_subtask(self):
        data = {
            "title": "Create Serializer",
            "description": "Build task serializer",
            "priority": "medium",
            "parent": self.task.id
        }
        response = self.client.post(
            "/api/tasks/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(
            response.data["parent"], self.task.id
        )

    def test_subtasks_cascade_delete(self):
        child = Task.objects.create(
            title="Child task",
            description="A subtask",
            priority="low",
            parent=self.task
        )
        self.task.delete()
        self.assertFalse(Task.objects.filter(id=child.id).exists())

