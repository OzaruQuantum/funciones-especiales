from setuptools import setup, find_packages

setup(
    name="funciones-especiales",
    version="1.0.0",
    author="Tu Nombre",
    author_email="tu@email.com",
    description="Visualizador interactivo de polinomios ortogonales y funciones de Bessel",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/tu-usuario/funciones-especiales",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.21.0",
        "scipy>=1.7.0",
        "matplotlib>=3.4.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "funciones-especiales=src.funcionesespeciales:main",
        ],
    },
)
