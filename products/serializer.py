#model serializer
from rest_framework.serializers import ModelSerializer
from  products.models import Product
from rest_framework.exceptions import ValidationError

class PrdSerializer(ModelSerializer):
    class Meta:
        model=Product
        fields= '__all__'

    def validate(self,validated_data):
        price=validated_data['price']
        if price<=0:
            raise ValidationError('Negative price is not acceptable')
        return validated_data
