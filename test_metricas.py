# test_metricas.py
from validador_tesis import validar_incremento_productividad

def test_validar_rango_productividad():
    # Caso de éxito: 30% de incremento por usar GitHub Copilot
    assert validar_incremento_productividad(30) is True
    # Caso de error: Un incremento negativo no es válido
    assert validar_incremento_productividad(-5) is False
    # Caso de error: Un incremento irreal mayor al 100%
    assert validar_incremento_productividad(150) is False