from setuptools import find_packages
from setuptools import setup

package_name = 'architecture_schemas'

setup(
    name=package_name,
    version='0.7.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name,
         [
             'schemas/skill.schema.json',
             'schemas/percept.schema.json',
         ]),
    ],
    install_requires=['setuptools'],
    package_data={'': [
        'schemas/skill.schema.json',
        'schemas/percept.schema.json',
    ]},
    zip_safe=True,
    author='Séverin Lemaignan',
    author_email='severin.lemaignan@pal-robotics.com',
    maintainer='Séverin Lemaignan',
    maintainer_email='severin.lemaignan@pal-robotics.com',
    keywords=['ROS'],
    classifiers=[
        'Intended Audience :: Developers',
        'License :: OSI Approved :: Apache Software License',
        'Programming Language :: Python',
        'Topic :: Software Development',
    ],
    description='JSON schemas for PAL software components.',
    license='Apache License, Version 2.0',
)
