from setuptools import setup, find_packages

setup(
    name="zqz_pypi",
    version="0.1.2",
    author="zqz",
    description="A Python package by zqz",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/QizhouZhang97/pypi.git",
    license="MIT",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.6",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
