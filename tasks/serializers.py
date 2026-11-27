
from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    subtasks = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Title cannot be empty."
            )
        return value.strip()

    def validate_description(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Description cannot be empty."
            )
        return value.strip()

    def validate_priority(self, value):
        if value not in ['low', 'medium', 'high']:
            raise serializers.ValidationError(
                "Priority must be low, medium, or high."
            )
        return value

    def validate_parent(self, value):
        if value and self.instance and value.pk == self.instance.pk:
            raise serializers.ValidationError(
                "A task cannot be its own parent."
            )
        return value

    def get_subtasks(self, obj):
        return TaskSerializer(
            obj.subtasks.all(),
            many=True,
            context=self.context
        ).data

