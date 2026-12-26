from pathlib import Path

from django.http import HttpResponse


def cover(request):
    cover_file = Path(__file__).resolve().parent / "static" / "cover"
    return HttpResponse(cover_file.read_text(encoding="utf-8"), content_type="text/html")
