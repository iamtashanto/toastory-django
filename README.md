# Toastory for Django

Display Django's built-in flash messages with Toastory and use the JavaScript toolkit for dialogs, sheets and loading overlays. Static assets are bundled in the Python distribution.

```sh
python -m pip install iamtashanto-toastory-django
```

Add `toastory_django` to `INSTALLED_APPS`. Enable the Django messages middleware, staticfiles app and the request template context processor. Add the tag once to your base template.

```django
{% load toastory %}
{% toastory_feedback %}
```

Use `django.contrib.messages.success(request, "Changes saved")` as usual. The browser module exposes `window.toastory` and dispatches the `toastory:ready` event when loaded. Client-side `confirm`, `prompt`, `sheet`, `bottomSheet` and `loading` call the bundled versions of [the Toastory web APIs](https://toastory.tashanto.com/docs). Continue to use Django's normal authorization and CSRF handling when submitting a confirmed action.

Run `python manage.py collectstatic` as part of the normal deployment.
