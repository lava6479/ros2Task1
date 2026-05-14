from setuptools import setup
from glob import glob
import os

package_name = 'data_collection_pipeline'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='you@example.com',
    description='ROS2 data collection pipeline',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'mock_publisher = data_collection_pipeline.mock_publisher:main',
            'fk_node = data_collection_pipeline.fk_node:main',
            'data_collector = data_collection_pipeline.data_collector:main',
        ],
    },
)
