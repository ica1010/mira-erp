from django.urls import resolve
from django.urls import reverse

from modules.authentification.models import User


def test_detail(user: User):
    assert (
        reverse("authentification:detail", kwargs={"pk": user.pk})
        == f"/users/{user.pk}/"
    )
    assert resolve(f"/users/{user.pk}/").view_name == "authentification:detail"


def test_update():
    assert reverse("authentification:update") == "/users/~update/"
    assert resolve("/users/~update/").view_name == "authentification:update"


def test_redirect():
    assert reverse("authentification:redirect") == "/users/~redirect/"
    assert resolve("/users/~redirect/").view_name == "authentification:redirect"
