# test_validador.py
from validador import validar_password
from classValidadorAcceso import ValidadorAcceso

def test_password_longitud_minima():
    # La prueba fallará porque 'validador.py' no existe aún
    assert validar_password("12345") is False
    assert validar_password("12345678") is True


def test_estudiante_con_credenciales_validas_autoriza_ingreso():
    # Given que el sistema de validación de la UTM está activo
    validador = ValidadorAcceso()

    # When el estudiante ingresa su ID "UTM-67890"
    resultado = validador.verificar_credenciales("UTM-67890")

    # Then el sistema debe autorizar el ingreso exitosamente
    assert resultado is True