from setuptools import find_packages, setup

package_name = 'hand_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jack',
    maintainer_email='jatep2005@gmail.com',
    description='Camera, Controller, and Recognizer for live gesture control',
    license='TODO',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    # Contains every node so that when you build ros knows what nodes are 
    # runnable.
    entry_points={
        'console_scripts': [
            'camera_node = hand_control.camera_node:main',
            'controller_node = hand_control.controller_node:main',
            'recognizer_node = hand_control.recognizer_node:main',
        ],
    },
)
