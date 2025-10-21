from rest_framework import serializers
from . models import User



class RegisterSerializer(serializers.ModelSerializer):
    role = serializers.ChoiceField(required = True, choices=User.ROLE_CHOICES)
    password = serializers.CharField(required = True, write_only = True)
    confirm_password = serializers.CharField(required = True, write_only = True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password', 'role']

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')


        if User.objects.filter(email = email).exists():
            raise serializers.ValidationError("Email ALready Exists")
        
        if password != confirm_password:
            raise serializers.ValidationError("Password is Not Same")
        
        if len(password) < 9:
            raise serializers.ValidationError("Password is Greater than 9 digits")
        
        return attrs
    

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user
    


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'role']


