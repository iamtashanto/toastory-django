import json
import re
import unittest

import django
from django.conf import settings

settings.configure(
    SECRET_KEY="toastory-test-key",
    STATIC_URL="/static/",
    INSTALLED_APPS=["django.contrib.messages", "django.contrib.staticfiles", "toastory_django"],
    TEMPLATES=[{
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": ["django.template.context_processors.request"]},
    }],
)
django.setup()

from django.contrib import messages
from django.contrib.messages.storage.cookie import CookieStorage
from django.contrib.staticfiles import finders
from django.template import Context, Template
from django.test import RequestFactory


class ToastoryTests(unittest.TestCase):
    def test_template_escapes_content_and_maps_level(self):
        request = RequestFactory().get("/")
        request._messages = CookieStorage(request)
        messages.success(request, "</script><script>example()</script>")
        markup = Template("{% load toastory %}{% toastory_feedback %}").render(Context({"request": request}))
        self.assertNotIn("<script>example()", markup)
        match = re.search(r'id="toastory-django-feedback" type="application/json">(.*?)</script>', markup)
        self.assertIsNotNone(match)
        item, = json.loads(match.group(1))
        self.assertEqual(item["options"]["type"], "success")
        self.assertEqual(item["title"], "</script><script>example()</script>")
        self.assertTrue(request._messages.used)

    def test_static_files_are_discoverable(self):
        for asset in ("toastory.js", "motion.js", "feedback.js", "ios-glass.css"):
            self.assertIsNotNone(finders.find(f"toastory_django/{asset}"))
