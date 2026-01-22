"""Setup script for TIL Finder."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="til-finder",
    version="1.0.0",
    author="Your Name",
    description="A fast CLI tool for managing and searching your Today I Learned snippets",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.1.7",
        "thefuzz>=0.19.0",
        "python-Levenshtein>=0.21.1",
        "pyperclip>=1.8.2",
    ],
    entry_points={
        "console_scripts": [
            "til=til_finder.cli:cli",
        ],
    },
)
