from setuptools import setup, find_packages

with open("README.md", "r") as markdown:
    long_description = markdown.read()

classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Intended Audience :: Developers",
    "Operating System :: Microsoft :: Windows :: Windows 11",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3"
]

setup(
    name="pyansiwrap",
    version="1.0",
    description="A simple, zero-dependency Python class for adding color and style to your terminal text.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://www.github.com/BoughtData92730/ansibeautifier",
    author="Tarun Simha",
    author_email="tarunsimha2509@gmail.com",
    license="MIT",
    classifiers=classifiers,
    keywords="",
    packages=find_packages(),
    install_requires=[""]
)
