from rest_framework import serializers
from wagtail.models import Page
from .models import HomePage


class StreamFieldSerializer(serializers.Serializer):
    """Serializer for Wagtail StreamField blocks"""

    def to_representation(self, instance):
        """
        Convert StreamField blocks to dictionary format.
        Each block is represented with its type and data.
        """
        if not instance:
            return []

        result = []
        for block in instance:
            block_data = {
                "type": block.block_type,
                "data": block.value
            }
            result.append(block_data)
        return result


class HomePageSerializer(serializers.ModelSerializer):
    """Serializer for HomePage"""

    body = StreamFieldSerializer(source="body", read_only=True)

    class Meta:
        model = HomePage
        fields = ["id", "title", "slug", "body", "first_published_at", "last_published_at"]
