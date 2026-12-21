from setuptools import find_packages, setup

HYPEN_E_DOT = "-e ."


def get_requirements(file_path: str) -> list[str]:
    """Return the list of package requirements."""
    with open(file_path, encoding="utf-8") as file_obj:
        requirements = [line.strip() for line in file_obj]

    requirements = [req for req in requirements if req]

    if HYPEN_E_DOT in requirements:
        requirements.remove(HYPEN_E_DOT)

    return requirements


setup(
    name="Ml-Project1",
    version="0.0.1",
    author="Aditya",
    author_email="adityabhoie310@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)