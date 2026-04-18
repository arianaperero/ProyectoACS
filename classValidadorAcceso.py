class ValidadorAcceso:
    def __init__(self):
        self.usuarios_autorizados = ["UTM-12345", "UTM-67890"]

    def verificar_credenciales(self, usuario_id):
        # Refactorización: Validamos formato y existencia
        if not usuario_id.startswith("UTM-"):
            return False
        return usuario_id in self.usuarios_autorizados