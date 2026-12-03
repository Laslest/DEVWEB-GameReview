from datetime import datetime

DIAS = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]


def tempo_relativo(data):
    """Formata datas como no Trabalho 1: "Há 2 horas", "Ontem, 18:30", "Segunda, 16:42"."""
    if data is None:
        return ""
    agora = datetime.now()
    diff = agora - data
    if diff.total_seconds() < 3600:
        minutos = max(1, int(diff.total_seconds() // 60))
        return f"Há {minutos} min"
    if data.date() == agora.date():
        horas = int(diff.total_seconds() // 3600)
        return f"Há {horas} hora{'s' if horas > 1 else ''}"
    dias = (agora.date() - data.date()).days
    if dias == 1:
        return f"Ontem, {data:%H:%M}"
    if dias < 7:
        return f"{DIAS[data.weekday()]}, {data:%H:%M}"
    return data.strftime("%d/%m/%Y")


def data_completa(data):
    return data.strftime("%d/%m/%Y às %H:%M") if data else ""


def registrar_filtros(app):
    app.jinja_env.filters["tempo_relativo"] = tempo_relativo
    app.jinja_env.filters["data_completa"] = data_completa
