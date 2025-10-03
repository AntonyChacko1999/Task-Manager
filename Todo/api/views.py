from django.shortcuts import render,redirect
from rest_framework import status
from rest_framework.views import APIView
from django.views.generic import View
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from api.serializers import *
from api.models import *
from api.forms import *



# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU5MzE5NzM2LCJpYXQiOjE3NTkzMTk0MzYsImp0aSI6ImNhNWI5MWNkNzgxODRlMjQ4NWQ3ZGFjZmJmOWZmZjRiIiwidXNlcl9pZCI6IjEifQ.9lKDc6fGPK-GG-vhyythG3WQbzEN7vHT-sMEi2YySGA






class UserRegisterView(APIView):

    def post(self, request):

        serializer = UserRegisterSerializer(data=request.data)

        if serializer.is_valid():
            
            user = serializer.save()

            # Create JWT tokens
            refresh = RefreshToken.for_user(user)

            return Response({
                "message": f"{user.username} created successfully",
                "role": user.role,
                "refresh": str(refresh),
                "access": str(refresh.access_token)
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        


class TaskListCreateView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):

        user = request.user

        if user.role in ["superadmin", "admin"]:

            tasks = Task.objects.all()

        else:  


            tasks = Task.objects.filter(assigned_to=user)

        serializer = TaskSerializer(tasks, many=True)

        return Response(serializer.data, status=200)

    def post(self, request, **kwargs):

        user = request.user

        if user.role not in ["superadmin", "admin"]:

            return Response({"error": "Only admins can create tasks"}, status=403)

        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=201)
        
        return Response(serializer.errors, status=400)
    



class TaskRetrieveUpdateDeleteView(APIView):
    
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return None

    def get(self, request, **kwargs):
        pk = kwargs.get("pk")
        task = self.get_object(pk)
        if not task:
            return Response({"error": "Task not found"}, status=404)

    
        if request.user.role == "user" and task.assigned_to != request.user:
            return Response({"error": "Not authorized"}, status=403)

        serializer = TaskSerializer(task)
        return Response(serializer.data)

    def put(self, request, **kwargs):
        pk = kwargs.get("pk")
        task = self.get_object(pk)
        if not task:
            return Response({"error": "Task not found"}, status=404)

        user = request.user

        # Role restrictions
        if user.role == "superadmin":
            serializer = TaskSerializer(task, data=request.data, partial=True)
        elif user.role == "admin":
            serializer = TaskSerializer(task, data=request.data, partial=True)
        else:  # normal user
            if task.assigned_to != user:
                return Response({"error": "Not authorized"}, status=403)
            allowed_data = {
                "status": request.data.get("status"),
                "completion_report": request.data.get("completion_report"),
                "worked_hours": request.data.get("worked_hours"),
            }
            serializer = TaskSerializer(task, data=allowed_data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, **kwargs):
        pk = kwargs.get("pk")
        task = self.get_object(pk)
        if not task:
            return Response({"error": "Task not found"}, status=404)

        if request.user.role not in ["superadmin", "admin"]:
            return Response({"error": "Not authorized to delete"}, status=403)

        task.delete()
        return Response({"message": "Task deleted successfully"}, status=204)
    




#  views for admin and superadmin dashboard


class SuperAdminDashboardView(View):

    def get(self, request):

        return render(request, "superadmin.html")
    



class AdminDashboardView(View):

    def get(self, request):

        return render(request, "admin.html")
    



#  views for assign task and completed task

class AssignTaskView(View):

    def get(self, request):

        form = Taskform()

        return render(request, "taskform.html", {"form": form})

    def post(self, request):

        form = Taskform(request.POST)

        if form.is_valid():

            form.save()

            return redirect("completedtasks")
        
        return render(request, "taskform.html", {"form": form})
    




class CompletedTasksView(View):

    def get(self, request):

        tasks = Task.objects.filter(status="Completed")

        return render(request, "completedtasks.html", {"tasks": tasks})




