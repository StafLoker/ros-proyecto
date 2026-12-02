"""Reloj compartido para la rutina simulada de los sensores."""

CICLO_SEGUNDOS = 120.0


def segundo_del_ciclo(reloj):
    """Devuelve la posición en el ciclo a partir del reloj de ROS."""
    return (reloj.now().nanoseconds / 1_000_000_000) % CICLO_SEGUNDOS
