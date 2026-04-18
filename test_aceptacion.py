from classValidadorAcceso import ValidadorAcceso

def test_aceptacion_institucional():
    validador = ValidadorAcceso()
    # Prueba de aceptación basada en el requisito real de la universidad
    assert validador.verificar_credenciales("UTM-12345") == True
    assert validador.verificar_credenciales("OTRO-12345") == False