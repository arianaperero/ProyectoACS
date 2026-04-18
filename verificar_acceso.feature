Feature: Control de Acceso a la Biblioteca
  Como sistema de seguridad autónomo
  Quiero validar los IDs de los estudiantes
  Para permitir el ingreso solo a personal autorizado

  Scenario: Acceso exitoso con ID institucional
    Given que el ValidadorAcceso está iniciado
    When el usuario ingresa el ID "UTM-12345"
    Then el resultado de la validación debe ser True