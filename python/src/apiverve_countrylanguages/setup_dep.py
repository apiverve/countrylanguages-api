from setuptools import setup, find_packages

setup(
    name='apiverve_countrylanguages',
    version='1.2.8',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'requests',
        'setuptools'
    ],
    description='Country Languages lists the official languages of any country by its ISO code or English name. It returns the common country name, formal official name, an array of official languages with their ISO 639-3 codes, and the total language count.',
    author='APIVerve',
    author_email='hello@apiverve.com',
    url='https://apiverve.com/marketplace/countrylanguages?utm_source=pypi&utm_medium=referral&utm_content=homepage',
    classifiers=[
        'Programming Language :: Python :: 3',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)
