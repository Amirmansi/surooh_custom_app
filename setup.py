from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in surooh_custom_app/__init__.py
from surooh_custom_app import __version__ as version

setup(
	name="surooh_custom_app",
	version=version,
	description="Surooh Custom App for new features and modifications",
	author="Ehsub",
	author_email="info@ehsub.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
