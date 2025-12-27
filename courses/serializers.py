from rest_framework import serializers
from .models import Course

class CourseSerializer(serializers.ModelSerializer):
    payment_redirect_url = serializers.SerializerMethodField()
    download_url = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'is_free', 'price', 'download_url', 'payment_redirect_url']

    def get_payment_redirect_url(self, obj):
        if not obj.is_free:
            return "http://localhost:50052/pay"
        return ""

    def get_download_url(self, obj):
        if obj.is_free:
            return obj.download_url
        return ""
