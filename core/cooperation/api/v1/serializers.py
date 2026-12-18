from rest_framework import serializers

from cooperation.models import CooperationRequest
from properties.models import Property

class CooperationRequestSerializer(serializers.ModelSerializer):
      property_title = serializers.ReadOnlyField(source='property.title')
      property_address = serializers.ReadOnlyField(source='property.address')
      property_price = serializers.ReadOnlyField(source='property.price')
      requester_name = serializers.SerializerMethodField()
      owner_name = serializers.SerializerMethodField()

      class Meta:
            model = CooperationRequest
            fields = '__all__'
            read_only_fields = ('requester', 'owner')

      def get_requester_name(self, obj):
            return f"{obj.requester.profile.first_name} {obj.requester.profile.last_name}"

      def get_owner_name(self, obj):
            return f"{obj.owner.profile.first_name} {obj.owner.profile.last_name}"

      def create(self, validated_data):
            property_obj = validated_data['property']
            validated_data['requester'] = self.context['request'].user
            validated_data['owner'] = property_obj.agent
            return super().create(validated_data)