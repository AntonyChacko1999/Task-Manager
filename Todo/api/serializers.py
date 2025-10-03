from rest_framework import serializers
from api.models import *



class UserRegisterSerializer(serializers.ModelSerializer):

    role = serializers.ChoiceField(
        choices=[("superadmin", "SuperAdmin"), ("admin", "Admin"), ("user", "User")],
        default="user"
    )

    class Meta:

        model = User

        fields = ["username", "password", "role"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        role = validated_data.pop("role", "user")

        user = User(**validated_data)
        user.set_password(password)  # hash password

        # Set role
        user.role = role

        user.save()
        return user





class TaskSerializer(serializers.ModelSerializer):

    class Meta:

        model = Task

        fields = "__all__"

        read_only_fields = ["assigned_to"]        

