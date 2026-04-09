from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT = "-e ."

def get_requirements(file_path: str) -> List[str]:
    """Return a list of requirements from the file, excluding invalid entries"""
    requirements = []
    with open(file_path) as file_obj:
        requirements = [req.strip() for req in file_obj.readlines()]  # strip removes spaces/newlines

        # remove '-e .' if present
        requirements = [req for req in requirements if req != HYPEN_E_DOT]
    return requirements

setup(
    name="MLproject",
    version="0.0.1",
    author="Prachi",
    author_email="prachivharkal@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)