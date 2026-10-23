"""
golgi, the KI trauma research group's Finder package: installed on a Mac, it puts Server Monitor's location in
Finder's sidebar (the server's shared folder and the group's SharePoint folders). The location itself is the app's
(cytoplasm's finderbridge.swift and extension.swift), shown only while golgi is installed; golgi has nothing else of
its own yet.
"""
from importlib.metadata import PackageNotFoundError, version as _version

# The version from pyproject.toml, as installed (pip install -e .); unknown when run from source without installing
try:
    __version__ = _version('golgi')
except PackageNotFoundError:
    __version__ = 'unknown'

__all__ = []
