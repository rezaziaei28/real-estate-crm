from rest_framework import serializers

from cooperation.models import CooperationRequest
from properties.models import Property

class CooperationRequestSerializer(serializers.ModelSerializer):
      property_title = serializers.ReadOnlyField(source='property.title')
      property_address = serializers.ReadOnlyField(source='property.address')
      property_price = serializers.ReadOnlyField(source='property.price')
      property_image = serializers.SerializerMethodField()
      requester_name = serializers.SerializerMethodField()
      requester_phone = serializers.SerializerMethodField()
      owner_name = serializers.SerializerMethodField()

      class Meta:
            model = CooperationRequest
            fields = '__all__'
            read_only_fields = ('requester', 'owner')

      def get_property_image(self, obj):
            img = obj.property.images.first()
            if img and img.image:
                  request = self.context.get('request')
                  if request:
                        return request.build_absolute_uri(img.image.url)
                  return img.image.url
            return None

      def get_requester_name(self, obj):
            return f"{obj.requester.profile.first_name} {obj.requester.profile.last_name}"

      def get_requester_phone(self, obj):
            return obj.requester.phone_number

      def get_owner_name(self, obj):
            if obj.owner:
                  return f"{obj.owner.profile.first_name} {obj.owner.profile.last_name}"
            return ''

      def create(self, validated_data):
            property_obj = validated_data['property']
            validated_data['requester'] = self.context['request'].user
            validated_data['owner'] = property_obj.agent
            if not validated_data.get('contact_phone'):
                  validated_data['contact_phone'] = self.context['request'].user.phone_number
            return super().create(validated_data)