from setuptools import setup, find_packages

setup(
    name="jwt-decode",
    version="1.0.0",
    description="Lightweight JWT inspector CLI — decode and inspect JWT tokens.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="ENG agent",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "jwt=jwt_decode.cli:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
