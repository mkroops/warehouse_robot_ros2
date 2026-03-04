from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    bringup_pkg = get_package_share_directory('warehouse_robot_bringup')

    # Gazebo + robot spawn
    sim_launch = os.path.join(bringup_pkg, 'launch', 'sim.launch.py')

    # slam toolbox parameters
    slam_params = os.path.join(bringup_pkg, 'config', 'slam_toolbox_params.yaml')


    # Convert PointCloud2 -> LaserScan
    pc_to_scan = Node(
        package='pointcloud_to_laserscan',
        executable='pointcloud_to_laserscan_node',
        name='pointcloud_to_laserscan',
        output='screen',
        parameters=[{
            'target_frame': 'lidar_link',
            'transform_tolerance': 0.01,
            'min_height': -0.05,
            'max_height': 0.05,
            'angle_min': -3.14159,
            'angle_max': 3.14159,
            'angle_increment': 0.00872665,
            'scan_time': 0.1,
            'range_min': 0.12,
            'range_max': 12.0,
            'use_inf': True,
        }],
        remappings=[
            ('cloud_in', '/scan_cloud'),
            ('scan', '/scan'),
        ]
    )


    # SLAM toolbox
    slam = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[slam_params, {'use_sim_time': True}],
    )


    return LaunchDescription([

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(sim_launch)
        ),

        pc_to_scan,

        slam
    ])