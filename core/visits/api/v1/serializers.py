from rest_framework import serializers

from visits.models import Visit


class VisitSerializer(serializers.ModelSerializer):
      property_title = serializers.ReadOnlyField(source='property.title')
      customer_name = serializers.SerializerMethodField()

      class Meta:
            model = Visit
            fields = '__all__'
            read_only_fields = ('agent',)

      def get_customer_name(self, obj):
            return f"{obj.customer.first_name} {obj.customer.last_name}"

      def create(self, validated_data):
            validated_data['agent'] = self.context['request'].user
            return super().create(validated_data)