import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool

from domotica.simulacion import segundo_del_ciclo


class Emisor(Node):
    def __init__(self):
        super().__init__('sensor_presencia_nodo')
        self.pub = self.create_publisher(
            Bool, "presencia_topic", 10)
        self.create_timer(1.0, self.publicar)

    def publicar(self):
        segundo = segundo_del_ciclo(self.get_clock())
        # La vivienda queda vacía entre la salida y el regreso.
        msg = Bool(data=not (25.0 <= segundo < 70.0))
        self.pub.publish(msg)
        self.get_logger().info(f'Enviado: {msg.data}')


def main():
    rclpy.init()
    rclpy.spin(Emisor())
    rclpy.shutdown()
