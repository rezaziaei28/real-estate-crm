from rest_framework import serializers

from customers.models import Customer


class CustomerSerializer(serializers.ModelSerializer):
      class Meta:
            model = Customer
            fields = '__all__'
            read_only_fields = ('agent',)

      def create(self, validated_data):
            validated_data['agent'] = self.context['request'].user
            return super().create(validated_data)