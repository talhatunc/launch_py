import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_dir = get_package_share_directory('launch_py')
    params_file = os.path.join(pkg_dir, 'config', 'params.yaml')

    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.5',
        description='kt1 kaplumbagasi linear_x hizi'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='2.0',
        description='kt2 kaplumbagasi linear_x hizi'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim1',
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim2',
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[params_file, {'linear_x': hiz1}],
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[params_file, {'linear_x': hiz2}],
        ),
    ])
