# validador.py
def validar_password(password):
    if len(password) >= 8:
        return True
    return False