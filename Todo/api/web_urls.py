from django.urls import path
from api.views import *



urlpatterns = [
     
      # urls for admin and superadmin dashboard 
     
     path("superadmin/dashboard/", SuperAdminDashboardView.as_view(), name="superadmindashboard"),
     path("admin/dashboard/", AdminDashboardView.as_view(), name="admindashboard"),
     path("assigntask/", AssignTaskView.as_view(), name="assigntask"),
     path("user/completedtasks/", CompletedTasksView.as_view(), name="completedtasks"),


]