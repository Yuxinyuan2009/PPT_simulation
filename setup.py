from setuptools import setup, find_packages

setup(
    name="PPT_simulation",
    version="1.0.0",
    description="PPT criterion for entanglement detection in two-qubit systems",
    author="Yu Xinyuan",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "PPT-sim=PPT_simulation.__main__:main",
        ]
    },
)