from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    """
    Reads a requirements file and returns a list of package requirements.

    :param file_path: Path to the requirements file
    :return: A list of package requirements without newline characters
    """
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()  # Read all lines from the file
        requirements = [req.replace("\n", "") for req in requirements]  # Remove newline characters
        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)  # Remove editable install requirement if present    
    return requirements

setup(
    name='insurance_ai_tools',  
    version='0.0.1',
    author='Asad Choudhary',  
    author_email='asadchoudhary321@gmail.com',  
    packages=find_packages(),  # Automatically find and include all packages
    install_requires=get_requirements('requirements.txt')  # List of dependencies
)