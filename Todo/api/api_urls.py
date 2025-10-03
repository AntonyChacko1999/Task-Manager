from django.urls import path
from api.views import *
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView




urlpatterns = [
     path("user/register/", UserRegisterView.as_view(), name="userregister"),
     path('token/',TokenObtainPairView.as_view(),name = 'token'),
     path('refresh/',TokenRefreshView.as_view(),name="refresh"),
     path("tasks/", TaskListCreateView.as_view(), name="tasklistcreate"),
     path("tasks/<int:pk>/",TaskRetrieveUpdateDeleteView.as_view(), name="taskupdate"),
     

]