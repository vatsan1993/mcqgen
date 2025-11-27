# this file is used to install local packages
from setuptools import setup, find_packages
setup(
    name='mcqgen',
    version='0.1',
    author='Srivatsan',
    packages=find_packages(),
    install_requires=[
        'openai',
        'langchain',
        'langchain-community',
        'streamlit',
        'python-env',
        'pyPDF2'
    ],
)
