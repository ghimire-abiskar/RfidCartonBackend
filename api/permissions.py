import os
import secrets

from rest_framework.permissions import BasePermission


def matches_api_key(provided_key, expected_key):
    return (
        bool(provided_key)
        and bool(expected_key)
        and secrets.compare_digest(provided_key, expected_key)
    )


class WindowsAPIKeyPermission(BasePermission):

    message = "A valid Windows API key is required."

    def has_permission(self, request, view):
        provided_key = request.headers.get('X-API-Key', '')
        windows_key = os.environ.get('WINDOWS_API_KEY', '')

        return matches_api_key(provided_key, windows_key)


class PackingListAPIKeyPermission(BasePermission):

    message = "A valid API key is required."

    def has_permission(self, request, view):
        provided_key = request.headers.get('X-API-Key', '')

        windows_key = os.environ.get('WINDOWS_API_KEY', '')
        android_key = os.environ.get('ANDROID_API_KEY', '')

        if matches_api_key(provided_key, windows_key):
            return True

        return (
            request.method == 'GET'
            and getattr(view, 'action', None) == 'by_barcode'
            and matches_api_key(provided_key, android_key)
        )