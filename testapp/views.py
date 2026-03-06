from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db import transaction
from django.db.transaction import atomic
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.template.loader import render_to_string

from testapp.forms import ImgForm
from testapp.models import Img


# @transaction.atomic
# def my_view(request):
#     if formset.is_valid():
#         with atomic():
#             # savepoint -> savepoint_commit
#             pass

def add_img(request):
    if request.session.test_cookie_worked():
        request.session.delete_test_cookie()
        print('COOKIES deleted')
    else:
        print('COOKIES не работают')

    request.session.set_test_cookie()

    if 'counter' in request.COOKIES:
        # cnt = int(request.COOKIES['counter']) + 1
        cnt = request.session['counter'] + 1
    else:
        cnt = 1


    if request.method == 'POST':
        form = ImgForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('testapp:add')
    else:
        form = ImgForm()

    imgs = Img.objects.all()

    context = {'form': form, 'imgs': imgs, 'counter': cnt}

    request.session['counter'] = cnt
    response = HttpResponse(render_to_string('testapp/add.html', context, request))
    response.set_cookie('counter', cnt)

    if cnt >= 10:
        response.delete_cookie('counter')

    return response
    # return render(request, 'testapp/add.html', context)



# user1 = User.objects.create_user('ivanov', password='1234567890', email='ivanov@site.kz')
# user2 = User.objects.create_user('petrov', password='1234567890', email='petrov@site.kz')
# user3 = User.objects.create_superuser('sidorov', password='7777777', email='sidorov@site.kz')
#
# admin = User.objects.get(name='admin')
# if admin.check_password('password'):
#     pass
# else:
#     pass
#
# admin.set_password('newpassword')
# admin.save()
#
# def my_login(request):
#     username = request.POST['username']
#     password = request.POST['password']
#     user = authenticate(request, username=username, password=password)
#     if user is not None:
#         login(request, user)
#     else:
#         pass
#
#
# def my_logout(request):
#     logout(request)
