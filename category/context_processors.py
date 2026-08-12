from . models import Category_model


def menu_link(request):
    link=Category_model.objects.all()

    return dict(link=link)