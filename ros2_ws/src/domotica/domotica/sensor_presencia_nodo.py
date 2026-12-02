import rclpy
from rclpy.node import Node
from my_interfaces.msg import MensajeTest
 
class Emisor(Node):
    def __init__(self):
        super().__init__('nodo_emisor')
        self.pub = self.create_publisher(
            MensajeTest, "mensajeTest_topic", 10)
        self.contador = 0
        self.create_timer(1.0, self.publicar)
    def publicar(self):
        msg = MensajeTest(numero=self.contador)
        self.pub.publish(msg)
        self.get_logger().info(f'Enviado: {msg.numero}')
        self.contador += 1
def main():
    rclpy.init()
    rclpy.spin(Emisor())
    rclpy.shutdown()
