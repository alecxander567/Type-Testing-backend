from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path("typing-text/", views.get_typing_text, name="get_typing_text"),
    path("results/save/", views.save_typing_result, name="save_typing_result"),
    path("results/", views.get_user_typing_results, name="get-results"),
    path('results/clear/', views.clear_typing_history, name='clear_typing_history'),
    path("profile/stats/", views.get_user_profile_stats, name='get_user_profile_stats'),
    path("profile/", views.user_profile_info, name='user_profile'),
]
