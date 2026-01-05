from django.shortcuts import render,HttpResponse,get_object_or_404,redirect
from datetime import date
from .models import *

# Create your views here.




# Create your views here.

# all_posts = [
#     {
#         "title" : "django-course",
#         "author" : "Behnam Alamshahi",
#         "image" : "Blog/Images/django.png",
#         "date" : date(2023,4,5),
#         "short_description" : "this is django from 0 to 100",
#         "content" : "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
#     },
#     {
#         "title" : "js-course",
#         "author" : "Behnam Alamshahi",
#         "image" : "Blog/Images/JavaScript.png",
#         "date" : date(2023,2,5),
#         "short_description" : "this is java Script from 0 to 100",
#         "content" : "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
#     },
#     {
#         "title" : "python-course",
#         "author" : "Behnam Alamshahi",
#         "image" : "Blog/Images/python.png",
#         "date" : date(2023,7,5),
#         "short_description" : "this is python from 0 to 100",
#         "content" : "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
#     }
# ]

def not_found_redirect(request):
    return render(request,"Blog/404.html")




def posts(request):
    all_posts = Posts.objects.all()
    # all_posts_sorted = sorted(all_posts,key=lambda every_post:every_post["date"],reverse=True)
    return render(request,"Blog/index.html",context={"all_posts" : all_posts})

def single_post(request,id_get):
    try:
        post = get_object_or_404(Posts,id=id_get)


        # junior Django dev
        # max_view = Posts.objects.order_by("-view").last()
        # [every_order_post for every_order_post in max_view][:2]

        max_views = [i for i in Posts.objects.order_by("-view")[:2]]
        

        post.view += 1

        post.save(update_fields=["view"])

        return render(request,"Blog/blog-detail.html",context={"post_detail" : post,"max_views" : max_views})
    except Exception as err:
        
        return redirect("not_found")

# def popular_post(request):
#     # max_view = Posts.objects.order_by("-view")
#     # return HttpResponse()
#     # max_views = []
#     # last_tow_pop_post = Posts.objects.order_by("-view")[:2]
#     # for i in last_tow_pop_post:
#     #     max_views.append(i.title)
    
#     return HttpResponse(f"this is result : {max_view}")
#     # return HttpResponse("<h1> popular Post    </h1>")


def submit_comment(request):
    if request.method == "POST":
        full_name = request.POST.get("fullname")
        phone_number = request.POST.get("phonenumber")
        comment = request.POST.get("comment_input")
        print(request.POST)
        return HttpResponse(f"{full_name} - {phone_number} - {comment}")