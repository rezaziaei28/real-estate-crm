from rest_framework import serializers

from properties.models import Property, PropertyImage


class PropertyImageSerializer(serializers.ModelSerializer):
      image = serializers.ImageField(use_url=True)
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
            property_obj = super().create(validated_data)

            # Handle uploaded images
            images = self.context['request'].FILES.getlist('images')
            for index, image in enumerate(images):
                  PropertyImage.objects.create(
                  property=property_obj,
                  image=image,
                  is_main=(index == 0)
                  )

            return property_obj
      