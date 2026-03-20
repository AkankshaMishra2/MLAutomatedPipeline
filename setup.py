from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    '''
    Reads the requirements.txt file and returns a list of dependencies.
    '''
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n", "") for req in requirements]

        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
    
    return requirements

setup(
    name='ML-Automated-Pipeline',
    version='1.0.0',
    description='An automated machine learning pipeline built for exploring and learning ML workflows.',
    author='Akanksha Mishra',
    author_email='akankshamishra@example.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)