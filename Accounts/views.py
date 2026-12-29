from django.shortcuts import render,redirect
from . forms import Registration_Form
from . models import Account_model
from django.contrib import messages,auth
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
from django.utils.encoding import force_bytes,force_str
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.urls import reverse

# Create your views here.
def registration(request):
    if request.method == 'POST':
        form=Registration_Form(request.POST)
        if form.is_valid():
            first_name=form.cleaned_data['first_name']
            last_name=form.cleaned_data['last_name']
            email=form.cleaned_data['email']
            phone_number=form.cleaned_data['phone_number']
            password=form.cleaned_data['password']
            username=email.split("@")[0]
            user=Account_model.objects.create_user(first_name=first_name,last_name=last_name,username=username,email=email,password=password)
            user.phone_number=phone_number
            user.save()
            
            return redirect('login')
            
    else:
       form=Registration_Form()
      
    context={
        'form':form
    }
    return render(request,"Account/registration.html",context)

def login(request):
    if request.method == 'POST':
        email=request.POST.get('email')
        password=request.POST.get('password')

        user=auth.authenticate(request,email=email,password=password)
        if user is not None:
            auth.login(request,user)
            return redirect('home')
        else:
            messages.warning(request,"Invalid User")
            return redirect('login')
    return render(request,"Account/login_page.html")

@login_required(login_url='login')
def logout(request):
    auth.logout(request)
    messages.success(request,"Logout Successfully")
    return redirect('login')


@login_required(login_url='login')
def dashboard(request):
    return render(request,"Account/dashboard.html")

# def forgot_password(request):
#     if request.method =='POST':
#         email=request.POST.get('email')
#         if Account_model.objects.filter(email=email).exists():
#             user=Account_model.objects.get(email__exact=email)

#             current_site=get_current_site(request)
#             mail_subject='Reset Your Password'
#             message=render_to_string('Account/forgot_password.html',{
#                 'user':user,
#                 'domain':current_site,
#                 'uid':urlsafe_base64_encode(force_bytes(user.pk)),
#                 'token':default_token_generator.make_token(user),
#             })
#             to_email=email
#             send_email=EmailMessage(mail_subject,message,to=[to_email])
#             send_email.send()
#             messages.success(request,"Password Reset email has been sent to your email")
#             return redirect('login')
#         else:
#             messages.warning(request,"Account doesnot Exist")
#             return redirect('forgot_password')
#     return render(request,"Account/forgot_password.html")

# FORGOT PASSWORD
def forgot_password(request):

    if request.method == 'POST':
        email = request.POST.get('email')

        if Account_model.objects.filter(email__iexact=email).exists():

            user = Account_model.objects.get(email__iexact=email)

            current_site = get_current_site(request)

            uid = urlsafe_base64_encode(force_bytes(user.pk))

            token = default_token_generator.make_token(user)

            reset_url = request.build_absolute_uri(
                reverse(
                    'reset_password',
                    kwargs={
                        'uidb64': uid,
                        'token': token
                    }
                )
            )

            subject = 'Reset Your Password'

            message = render_to_string(
                'Account/reset_password_email.html',
                {
                    'user': user,
                    'domain': current_site.domain,
                    'reset_url': reset_url,
                }
            )

            send_mail(
                subject,
                message,
                None,
                [email],
                fail_silently=False
            )

        # Same response whether email exists or not
        messages.success(
            request,
            "If an account exists with that email, a password reset link has been sent."
        )

        return redirect('login')

    return render(request, "Account/forgot_password.html")


# RESET PASSWORD
def reset_password(request, uidb64, token):

    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = Account_model.objects.get(pk=uid)

    except (TypeError, ValueError, OverflowError, Account_model.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):

        if request.method == 'POST':

            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')

            if not password or not confirm_password:
                messages.warning(request, "Please fill in both password fields.")

            elif password != confirm_password:
                messages.warning(request, "Passwords do not match.")

            else:
                user.set_password(password)
                user.save()

                messages.success(
                    request,
                    "Password has been reset successfully. Please login."
                )

                return redirect('login')

        return render(request, "Account/reset_password.html")

    else:
        messages.error(
            request,
            "This password reset link is invalid or has expired."
        )

        return redirect('forgot_password')


