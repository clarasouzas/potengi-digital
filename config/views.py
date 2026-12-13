from django.conf import settings
from django.http import Http404, HttpResponse


def manual_usuario(request):
    """Serve o Manual do Usuário mantido na pasta docs do repositório."""
    manual_path = settings.BASE_DIR / "docs" / "index.html"

    try:
        conteudo = manual_path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise Http404("Manual do Usuário não encontrado.") from exc

    return HttpResponse(conteudo, content_type="text/html; charset=utf-8")
