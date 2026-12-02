from math import cos, tau

import rclpy
from rclpy.node import Node
from domotica_interfaces.msg import Ambiente

from domotica.simulacion import CICLO_SEGUNDOS, segundo_del_ciclo


class Emisor(Node):
    def __init__(self):
        super().__init__('sensor_ambiente_nodo')
        self.pub = self.create_publisher(
            Ambiente, "ambiente_topic", 10)
        self.create_timer(1.0, self.publicar)

    def publicar(self):
        fase = segundo_del_ciclo(self.get_clock()) / CICLO_SEGUNDOS
        nivel_diurno = (1.0 - cos(tau * fase)) / 2.0
        # La habitación alcanza su máxima temperatura después del pico de luz.
        temperatura = 21.5 - 3.5 * cos(tau * (fase - 0.12))
        luminosidad = 10.0 + 590.0 * nivel_diurno ** 2
        msg = Ambiente(
            habitacion='salon',
            temperatura=round(temperatura, 2),
            luminosidad=round(luminosidad, 2),
        )
        self.pub.publish(msg)
        self.get_logger().info(f'Enviado: {temperatura:.2f} °C, {luminosidad:.2f} lux')


def main():
    rclpy.init()
    rclpy.spin(Emisor())
    rclpy.shutdown()
