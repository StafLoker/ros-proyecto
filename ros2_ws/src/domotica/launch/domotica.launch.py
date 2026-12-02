from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    simulate = LaunchConfiguration('simular_sensores')

    return LaunchDescription([
        DeclareLaunchArgument(
            'simular_sensores',
            default_value='true',
            description='Arranca los tres sensores simulados si es true.',
        ),
        Node(package='domotica', executable='agregador_nodo', output='screen'),
        Node(package='domotica', executable='controlador_nodo', output='screen'),
        Node(
            package='domotica',
            executable='sensor_accesos_nodo',
            output='screen',
            condition=IfCondition(simulate),
        ),
        Node(
            package='domotica',
            executable='sensor_ambiente_nodo',
            output='screen',
            condition=IfCondition(simulate),
        ),
        Node(
            package='domotica',
            executable='sensor_presencia_nodo',
            output='screen',
            condition=IfCondition(simulate),
        ),
    ])
