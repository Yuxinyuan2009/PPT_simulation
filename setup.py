from setuptools import setup, find_packages

setup(
    name="PPT_simulation",
    version="1.0.0",
    description="PPT criterion for entanglement detection in two-qubit systems",
    author="Yu Xinyuan",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.24.4",
        "tqdm>=4.67.1",
    ],
    extras_require={
        "test": [
            "pytest>=9.0.3",
            "pytest-timeout>=2.4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "PPT-sim=PPT_simulation.__main__:main",
        ]
    },
    python_requires=">=3.8",
)