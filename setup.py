import os
import sys

from setuptools import find_packages, setup

if sys.version_info < (3, 6):
    print(sys.stderr, "{}: need Python 3.6 or later.".format(sys.argv[0]))
    print(sys.stderr, "Your Python is {}".format(sys.version))
    sys.exit(1)


ROOT_DIR = os.path.dirname(__file__)


setup(
    name="py-pdf-parser",
    packages=find_packages(exclude=["tests", "tests.*", "docs", "docs.*"]),
    version="0.13.1",
    url="https://github.com/jstockwin/py-pdf-parser",
    license="BSD",
    description="A tool to help extracting information from structured PDFs.",
    long_description=open(os.path.join(ROOT_DIR, "README.md")).read(),
    long_description_content_type="text/markdown",
    author="Jake Stockwin",
    author_email="jstockwin@gmail.com",
    include_package_data=True,
    install_requires=[
        "pdfminer.six==20260107",
        "docopt==0.6.2",
        "wand==0.7.4",
    ],
    extras_require={
        "dev": [
            "matplotlib==3.11.2",
            "pillow==13.0.0",
            "pyvoronoi==1.2.8",
            "shapely==2.2.0",
        ],
        "test": [
            "ddt==1.7.2",
            "matplotlib==3.11.2",
            "mock==5.2.0",
            "nose==1.3.7",
            "pillow==13.0.0",
            "recommonmark==0.7.1",
            "sphinx-autobuild==2025.8.25",
            "sphinx-rtd-theme==3.1.1",
            "Sphinx==9.2.0",
        ],
    },
)
