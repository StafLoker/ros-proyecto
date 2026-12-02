import rclpy
from rclpy.node import Node
from domotica_interfaces.msg import Accesos

from domotica.simulacion import segundo_del_ciclo


class Emisor(Node):
    def __init__(self):
        super().__init__('sensor_accesos_nodo')
        self.pub = self.create_publisher(
            Accesos, "accesos_topic", 10)
        self.create_timer(1.0, self.publicar)

    def publicar(self):
        segundo = segundo_del_ciclo(self.get_clock())
        abiertos = []
        # La puerta se abre brevemente al salir y al regresar.
        if 22.0 <= segundo < 25.0 or 69.0 <= segundo < 72.0:
            abiertos.append('puerta_principal')
        # La ventana solo se abre para ventilar cuando hay alguien en casa.
        if 8.0 <= segundo < 19.0 or 82.0 <= segundo < 102.0:
            abiertos.append('ventana_salon')
        msg = Accesos(abiertos=abiertos)
        self.pub.publish(msg)
        self.get_logger().info(f'Enviado: {msg.abiertos}')


def main():
    rclpy.init()
    rclpy.spin(Emisor())
    rclpy.shutdown()
