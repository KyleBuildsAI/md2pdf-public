"""Package setup for md2pdf."""

from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", encoding="utf-8") as fh:
    requirements = [
        line.strip()
        for line in fh
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="md2pdf",
    version="0.1.0",
    author="OpenClaw",
    description="Convert Markdown to beautifully styled PDFs with themes, code highlighting, and table of contents",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/KyleBuildsAI/md2pdf-public",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "md2pdf=md2pdf.cli:app",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Text Processing :: Markup :: Markdown",
        "Topic :: Printing",
    ],
    keywords="markdown pdf converter themes syntax-highlighting",
)
