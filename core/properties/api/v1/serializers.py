from rest_framework import serializers

from properties.models import Property, PropertyImage


class PropertyImageSerializer(serializers.ModelSerializer):

      class Meta:
            model = PropertyImage
            fields = ('id', 'image', 'is_main')


class PropertySerializer(serializers.ModelSerializer):
      agent_name = serializers.SerializerMethodField()
      images = PropertyImageSerializer(many=True, read_only=True)

      class Meta:
            model = Property
            fields = '__all__'
            read_only_fields = ('agent',)

      def get_agent_name(self, obj):
            profile = obj.agent.profile
            return f"{profile.first_name} {profile.last_name}"

      def create(self, validated_data):
            validated_data['agent'] = self.context['request'].user
            return super().create(validated_data)