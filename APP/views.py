from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import User, Category


def user_login(request):
    if request.method == 'POST':
        full_name = request.POST.get('FullName')
        password = request.POST.get('password')

        try:
            user = User.objects.get(FullName=full_name)
            if user.password == password:
                request.session['user_id'] = user.id
                request.session['full_name'] = user.FullName
                request.session['is_superuser'] = user.is_superuser

                messages.success(request, f'Добро пожаловать, {user.FullName}!')
                return redirect('index')
            else:
                messages.error(request, 'Неверный пароль')
        except User.DoesNotExist:
            messages.error(request, 'Пользователь не найден')

    return render(request, 'login.html')


def registr(request):
    if request.method == 'POST':
        full_name = request.POST.get('FullName')
        password = request.POST.get('password')
        phone_number = request.POST.get('phone_number')
        birth_date = request.POST.get('birth_date')
        category_id = request.POST.get('Category')

        if User.objects.filter(FullName=full_name).exists():
            messages.error(request, 'Пользователь с таким ФИО уже существует')
            return render(request, 'registr.html')

        User.objects.create(
            FullName=full_name,
            password=password,
            phone_number=phone_number,
            birth_date=birth_date,
            Category_id=category_id,
            is_superuser=False
        )
        messages.success(request, 'Регистрация прошла успешно!')
        return redirect('login')

    return render(request, 'registr.html')


def index(request):
    if not request.session.get('user_id'):
        messages.error(request, 'Пожалуйста, войдите в систему')
        return redirect('login')

    show_users = User.objects.all()
    context = {
        'show_users': show_users,
        'is_superuser': request.session.get('is_superuser', False),
        'full_name': request.session.get('full_name')
    }
    return render(request, 'index.html', context)


def delete_user(request, user_id):
    if not request.session.get('is_superuser'):
        messages.error(request, 'У вас нет прав!')
        return redirect('index')

    user = get_object_or_404(User, id=user_id)
    if user.id == request.session.get('user_id'):
        messages.error(request, 'Нельзя удалить себя!')
    else:
        user.delete()
        messages.success(request, f'Пользователь {user.FullName} успешно удалён')

    return redirect('index')


def edit_user(request, user_id):
    if not request.session.get('is_superuser'):
        messages.error(request, 'У вас нет прав!')
        return redirect('index')

    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        user.FullName = request.POST.get('FullName')
        user.phone_number = request.POST.get('phone_number')
        user.birth_date = request.POST.get('birth_date')
        user.Category_id = request.POST.get('Category')
        user.is_superuser = bool(request.POST.get('is_superuser'))

        new_password = request.POST.get('password')
        if new_password:
            user.password = new_password

        user.save()
        messages.success(request, f'Данные пользователя {user.FullName} обновлены')
        return redirect('index')

    categories = Category.objects.all()
    context = {
        'user': user,
        'categories': categories
    }
    return render(request, 'edit_user.html', context)


def logout_view(request):
    request.session.flush()
    messages.success(request, 'Вы вышли из аккаунта')
    return redirect('login')