"""Render Django flash messages as escaped Toastory browser notifications."""

from django import template
from django.contrib import messages
from django.utils.html import json_script

register = template.Library()
TONES = {
    messages.DEBUG: "message",
    messages.INFO: "info",
    messages.SUCCESS: "success",
    messages.WARNING: "warning",
    messages.ERROR: "error",
}


@register.inclusion_tag("toastory_django/feedback.html", takes_context=True)
def toastory_feedback(context):
    """Render feedback and consume Django messages once."""
    request = context.get("request")
    storage = messages.get_messages(request) if request is not None else ()
    payload = [
        {"kind": "toast", "title": str(message), "options": {"type": TONES.get(message.level, "message")}}
        for message in storage
    ]
    return {"toastory_payload": json_script(payload, "toastory-django-feedback")}
