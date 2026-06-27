from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def login_(request):
    if request.method == 'POST':
        u = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if u:
            login(request, u)
            return redirect('home')

        return render(
            request,
            'login_.html',
            {'error': 'Username or Password is incorrect'}
        )

    return render(request, 'login_.html')


def register(request):
    if request.method == 'POST':

        username = request.POST['username']

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'register.html',
                {'error': 'Username already exists'}
            )

        User.objects.create_user(
            first_name=request.POST['fname'],
            last_name=request.POST['lname'],
            email=request.POST['email'],
            username=username,
            password=request.POST['password']
        )

        return redirect('login_')

    return render(request, 'register.html')


@login_required(login_url='login_')
def updateProfile(request):
    data = request.user

    if request.method == 'POST':

        data.first_name = request.POST['fname']
        data.last_name = request.POST['lname']
        data.email = request.POST['email']

        data.save()

        return redirect('profile')

    return render(
        request,
        'updateProfile.html',
        {'data': data}
    )


@login_required(login_url='login_')
def resetPass(request):
    user = request.user

    if request.method == 'POST':

        if 'old_pass' in request.POST:

            old = request.POST['old_pass']

            u = authenticate(
                username=user.username,
                password=old
            )

            if u:
                return render(
                    request,
                    'resetPass.html',
                    {'new_pass': True}
                )

            return render(
                request,
                'resetPass.html',
                {'error': 'Old Password is incorrect'}
            )

        if 'new_pass' in request.POST:

            new = request.POST['new_pass']

            if user.check_password(new):
                return render(
                    request,
                    'resetPass.html',
                    {'error': 'New Password cannot be same as old password'}
                )

            user.set_password(new)
            user.save()

            return redirect('login_')

    return render(request, 'resetPass.html')


def forgetPass(request):
    if request.method == 'POST':

        username = request.POST['username']

        try:
            u = User.objects.get(username=username)

            request.session['fp_user'] = u.username

            return redirect('new_password')

        except User.DoesNotExist:

            return render(
                request,
                'forgetPass.html',
                {'error': 'Invalid Username'}
            )

    return render(request, 'forgetPass.html')


def new_password(request):

    username = request.session.get('fp_user')

    if username is None:
        return redirect('forgetPass')

    user = User.objects.get(username=username)

    if request.method == 'POST':

        new_pass = request.POST['new']

        if user.check_password(new_pass):

            return render(
                request,
                'newpass.html',
                {'error': 'New password should not be same as old password'}
            )

        user.set_password(new_pass)
        user.save()

        del request.session['fp_user']

        return redirect('login_')

    return render(request, 'newpass.html')


def logout_(request):
    logout(request)
    return redirect('login_')

def profile(request):
    return render(request, 'profile.html')