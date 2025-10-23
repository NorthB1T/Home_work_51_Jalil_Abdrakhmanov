from django.shortcuts import render, redirect
from .cat_db import CatDB


cat_instance = None

def index_view(request):
    global cat_instance
    if request.method == "GET":
        return render(request, 'index.html')
    elif request.method == "POST":
        name = request.POST.get('cat_name')
        cat_instance = CatDB(name)
        return redirect('cat_info')


def cat_info_view(request):
    global cat_instance
    if not cat_instance:
        return redirect('index')

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "feed":
            cat_instance.feed()
        elif action == "play":
            cat_instance.play()
        elif action == "sleep":
            cat_instance.sleep()
        elif action == "give_fish":
            cat_instance.give_fish()


    context = {
        "title": cat_instance.name,
        "age": cat_instance.age,
        "satiety": cat_instance.satiety,
        "happiness": cat_instance.happiness,
        "avatar": cat_instance.avatar,
        "sleeping": cat_instance.sleeping
    }
    return render(request, "cat_info.html", context)