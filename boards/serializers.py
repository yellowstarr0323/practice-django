from rest_framework import serializers

from .models import Board


class BoardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Board
        fields = "__all__"

    def get_fields(self):
        fields = super().get_fields()
        if self.instance is not None:
            fields['authors'].read_only= True
        return fields

    