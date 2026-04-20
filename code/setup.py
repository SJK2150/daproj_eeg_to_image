from setuptools import setup, find_packages

setup(
    name='reservoir dogs',
    version='0.0.1',
    description='',
    packages=find_packages(),
    install_requires=[
        'torch',
        'numpy',
        'tqdm',
        'timm'
    ],
)

