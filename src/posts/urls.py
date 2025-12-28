from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello),
    path ('',views.posts_lists),
    path ('<int:id>/',views.post_avecid),

]