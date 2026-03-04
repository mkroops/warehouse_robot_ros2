from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
import xacro


def generate_launch_description():
    desc_pkg = get_package_share_directory('warehouse_robot_description')
    worlds_pkg = get_package_share_directory('warehouse_worlds')

    world_path = os.path.join(worlds_pkg, 'worlds', 'warehouse.world')
    xacro_path = os.path.join(desc_pkg, 'urdf', 'warehouse_bot.urdf.xacro')

    gazebo_launch = os.path.join(
        get_package_share_directory('gazebo_ros'),
        'launch',
        'gazebo.launch.py'
    )

    robot_description = xacro.process_file(xacro_path).toxml()

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'use_sim_time': True,
            'robot_description': robot_description
        }]
    )

    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'warehouse_bot',
            '-x', '0', '-y', '0', '-z', '0.2'
        ],
        output='screen'
    )

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch),
            launch_arguments={'world': world_path}.items()
        ),
        robot_state_publisher,
        spawn_robot
    ])