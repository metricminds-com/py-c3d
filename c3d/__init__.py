"""
---------------------
Python C3D Processing
---------------------

This package provides pure Python modules for reading, writing, and editing binary
motion-capture files in the [C3D file format].

[C3D file format]: https://www.c3d.org/HTML/default.htm

Installing
----------

See the [main page] or [github page].

[main page]: https://mattiasfredriksson.github.io/py-c3d/
[github page]: https://github.com/EmbodiedCognition/py-c3d

.. include:: ../docs/examples.md

"""
from .reader import Reader
from .writer import Writer
from .parameter import Param
from .group import Group
from .dtypes import DataTypes, PROCESSOR_INTEL, PROCESSOR_MIPS, PROCESSOR_DEC

__all__ = ["Reader", "Writer", "DataTypes", "Param", "Group", "PROCESSOR_INTEL", "PROCESSOR_MIPS", "PROCESSOR_DEC"]

__version__ = "0.4.0"
