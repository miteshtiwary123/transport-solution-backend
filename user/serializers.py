from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'mobile', 'name', 'user_type', 'is_active']
        read_only_fields = ['id']


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'mobile', 'name', 'password', 'user_type']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User.objects.create_user(**validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user


class UserUpdateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = ['name', 'mobile', 'user_type', 'password', 'is_active']

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)

        # Build absolute profile pic URL if available
        request = self.context.get("request")
        if self.user.profile_pic:
            profile_pic_url = (
                request.build_absolute_uri(self.user.profile_pic.url)
                if request else self.user.profile_pic.url
            )
        else:
            profile_pic_url = None

        # Add custom user data
        data.update({
            "id": self.user.id,
            "name": self.user.name or "",
            "mobile": self.user.mobile,
            "user_type": self.user.user_type,
            "profile_pic": profile_pic_url,
        })
        return data
