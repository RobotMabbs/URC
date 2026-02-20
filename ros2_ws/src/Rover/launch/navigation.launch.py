from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    nav2_launch_dir = FindPackageShare('nav2_bringup').find('nav2_bringup')
    
    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([nav2_launch_dir, '/launch/navigation_launch.py']),
            launch_arguments={
                'use_sim_time': 'true',
                'params_file': 'src/Rover/config/nav2_params.yaml'
            }.items(),
        ),
    ])
