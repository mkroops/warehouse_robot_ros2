Warehouse Robot (ROS 2 + Gazebo)

This project simulates a warehouse mobile robot using ROS 2 Humble and Gazebo.
The robot is equipped with a differential drive base, a 2D LiDAR, and an RGB camera.
It supports SLAM mapping using slam_toolbox and visualization in RViz.

Packages

warehouse_robot_description
Contains the URDF/Xacro robot model including the differential drive base, LiDAR sensor, and RGB camera.

warehouse_worlds
Contains the Gazebo warehouse environment used for simulation.

warehouse_robot_bringup
Contains launch files, SLAM configuration, and saved maps.

Build the Workspace

Open a terminal and run:

cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash

Run the Simulation

Launch the robot in Gazebo:

ros2 launch warehouse_robot_bringup sim.launch.py

This will start:

Gazebo simulator

Robot model spawn

Sensors (LiDAR and camera)

TF tree

RViz visualization

Teleoperate the Robot

Open a new terminal and run:

source ~/ros2_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard

Use the keyboard to move the robot inside the warehouse.

Run SLAM Mapping

Launch SLAM using slam_toolbox:

ros2 launch warehouse_robot_bringup slam.launch.py

Drive the robot around the warehouse environment to build the occupancy grid map in RViz.

Save the Map

After mapping is complete, save the generated map:

ros2 run nav2_map_server map_saver_cli -f src/warehouse_robot_bringup/maps/warehouse_map

This will generate two files:

warehouse_map.pgm
warehouse_map.yaml

These files store the occupancy grid map and its metadata.

Important ROS Topics

/cmd_vel – Robot velocity commands
/odom – Robot odometry
/scan – LiDAR scan data
/camera/image_raw – Camera image stream
/map – Occupancy grid map
/tf – Transform frames used by ROS