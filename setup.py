from setuptools import find_packages, setup

package_name = 'super_saponchik_study_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name + '/launch', ['launch/robot_system.launch.py']),
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='spn',
    maintainer_email='spn@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'turtle_carrot_tf = super_saponchik_study_pkg.turtle_carrot_tf:main',
            'overflow_listener = super_saponchik_study_pkg.overflow_listener:main',
            'even_number_publisher = super_saponchik_study_pkg.even_number_publisher:main',
            'time_printer = super_saponchik_study_pkg.time_printer:main',
        ],
    },
)
