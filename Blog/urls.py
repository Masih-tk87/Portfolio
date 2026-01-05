from django.urls import path
from .views import *

urlpatterns = [
    path("notfound/",not_found_redirect,name="not_found"),
    path("posts/",posts,name= "posts"),
    path("single-post/<str:id_get>",single_post,name= "single_post"),
    path("submit-comment/",submit_comment,name="submit_comment")
    # path("popular-posts/",popular_post,name= "pop_post")
]