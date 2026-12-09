from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

PACKAGE = 'super_saponchik_study_pkg'
MODES = {
    'default': (8.0, 80, '/even_numbers'),
    'fast': (20.0, 50, '/even_numbers_fast'),
    'slow': (5.0, 150, '/even_numbers_slow'),
}


def start_nodes(context):
    mode = LaunchConfiguration('mode').perform(context)
    frequency, threshold, mode_topic = MODES[mode]
    numbers_topic = LaunchConfiguration('numbers_topic').perform(context)
    overflow_topic = LaunchConfiguration('overflow_topic')

    return [
        Node(
            package=PACKAGE,
            executable='even_number_publisher',
            name=LaunchConfiguration('publisher_name'),
            parameters=[{
                'publish_frequency': frequency,
                'overflow_threshold': threshold,
            }],
            remappings=[
                ('even_numbers', numbers_topic or mode_topic),
                ('overflow', overflow_topic),
            ],
            output='screen',
        ),
        Node(
            package=PACKAGE,
            executable='overflow_listener',
            name=LaunchConfiguration('listener_name'),
            remappings=[('overflow', overflow_topic)],
            output='screen',
        ),
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('mode', default_value='default', choices=list(MODES)),
        DeclareLaunchArgument('publisher_name', default_value='even_pub'),
        DeclareLaunchArgument('listener_name', default_value='overflow_listener'),
        DeclareLaunchArgument('numbers_topic', default_value=''),
        DeclareLaunchArgument('overflow_topic', default_value='/overflow'),
        OpaqueFunction(function=start_nodes),
    ])
