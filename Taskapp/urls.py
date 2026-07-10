
from django.urls import path
from . import views

urlpatterns = [
    path('',views.base_view,name='base'),
    path('register/',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('task/',views.task_view,name="task"),
    path('add/',views.addtask_view,name="addtask"),
    path('update/<int:id>/',views.updatetask_view,name='update'),
    path('delete/<int:id>/',views.deletetask_view,name='delete'),

]
