from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    hostname = '192.168.0.55'
    buffer_size = 200
    topic_namespace = 'vicon'

    return LaunchDescription([Node(
            package='vicon_receiver', executable='vicon_client', output='screen',
            parameters=[{'hostname': hostname, 'buffer_size': buffer_size, 'namespace': topic_namespace}],
            remappings=[('/vicon/parrot_4K/parrot_4K', '/anafi2/drone/pose'), ('/vicon/parrot_usa/parrot_usa', '/anafi1/drone/pose')]
            )])
        
