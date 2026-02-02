from typing import List

from setuptools import find_packages,setup # type: ignore

def get_requirements():
    try:
        requires : List = []
        with open("requirements.txt" , "rb") as file:
            lines = file.readlines() 
            for lib in lines:
                lib = lib.strip()
                if (lib and lib!="-e ."):
                    requires.append(lib)
    except FileNotFoundError:
        print("requirements.txt does not exist")
    return requires

setup(
    name = "Tweet Sentiment Analysis",
    version = "0.0.0.0",
    author = "Prashank Sahu",
    author_email = "immblogs2@gmail.com",
    packages = find_packages(),
    install_requires = get_requirements()
)