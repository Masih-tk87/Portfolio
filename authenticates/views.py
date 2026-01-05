from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout 
from django.contrib import messages

def login_user(request):
    if request.method == "POST":
        phone = request.POST.get("phone")  
        password = request.POST.get("password")

        user = authenticate(request, username=phone, password=password)

        if user is not None and phone.isdigit() and phone.startswith("09") and len(phone) == 11:
            login(request, user)
            messages.success(request, f"خوش اومدی کاربر {user}")
            return redirect("home")
        else:
            messages.error(request, "شماره تلفن یا رمز عبور اشتباه است.")
            return redirect("login_user")

    return render(request, "authenticates/login.html")




def signup_user(request):
    if request.method == "POST":
        phone_number = request.POST.get("phoneNumber")
        password = request.POST.get("PASSWORD")
        password_confirm = request.POST.get("PASSWORD-confirm")


        if not phone_number or not phone_number.isdigit() or not phone_number.startswith("09") or len(phone_number) != 11:
            messages.error(request, "شماره تلفن معتبر نیست.")
            return redirect("signup_user")

        if not password or not password_confirm:
            messages.error(request, "رمز عبور را وارد کنید.")
            return redirect("signup_user")

        if password != password_confirm:
            messages.error(request, "رمز عبور و تکرار آن مطابقت ندارند.")
            return redirect("signup_user")

        if User.objects.filter(username=phone_number).exists():
            messages.error(request, "این شماره قبلاً ثبت شده است.")
            return redirect("signup_user")

        try:
            user = User.objects.create_user(username=phone_number, password=password)
            user.save()
            messages.success(request, f"کاربر {user} با موفقیت ثبت شد. لطفاً وارد شوید.")
            return redirect("login_user")
        except Exception:
            messages.error(request, "خطایی در ثبت نام رخ داده است.")
            return redirect("signup_user")
            

    return render(request, "authenticates/signup.html")





def logout_user(request):
    logout(request)
    messages.success(request, "You have successfully logged out!")
    return redirect('home')   



def forgot_password(request):
    return render(request, "authenticates/forgot_password.html")