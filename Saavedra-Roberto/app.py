def iniciar_app():
    return "Aplicacion base DevOps activa"


def login(usuario):
    return f"Sesion iniciada para {usuario}"


def dashboard(rol):
    return f"Panel cargado para rol {rol}"


if __name__ == "__main__":
    print(iniciar_app())
    print(login("demo"))
    print(dashboard("admin"))