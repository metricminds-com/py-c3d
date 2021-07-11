py-c3d
======

This is a small library for reading and writing C3D binary files. C3D files are
a standard format for recording 3-dimensional time sequence data, especially
data recorded by a 3D motion tracking apparatus.

Installing
----------

Install with pip (currently outdated, download package from github instead)::

    pip install c3d

Or if you'd like to use the bleeding-edge version, just clone the github
repository and build and install using the normal Python setup process::

    pip install git+https://github.com/EmbodiedCognition/py-c3d

Usage
-----

Documentation and examples are available in the `package documentation`_.

Tools
~~~~~

This package includes scripts_ for converting C3D motion data to CSV format
(``c3d2csv``) and an OpenGL-based visualization tool for observing the motion
described by a C3D file (``c3d-viewer``).

Note for the viewer you need to install `pyglet`.
This can be done by installing the gui extra of py-c3d:

    pip install "c3d[gui]"

.. _scripts: ./scripts

Library
~~~~~~~

To use the C3D library, just import the package and create a ``Reader`` and/or
``Writer`` depending on your intended usage

.. code-block:: python

    import c3d

    with open('my-motion.c3d', 'rb') as file:
        reader = c3d.Reader(file)
        for i, points, analog in reader.read_frames():
            print('frame {}: point {}, analog {}'.format(
                  i, points.shape, analog.shape))

The librart also provide functionality for editing both frame and metadata fields; 
see the `package documentation`_ for more details.

.. _package documentation: https://mattiasfredriksson.github.io/py-c3d/c3d/

Developer Install
~~~~~~~~~~~~~~~~~

To work on `c3d`, first install `poetry <https://python-poetry.org>`_ and then run:

    git clone https://github.com/EmbodiedCognition/py-c3d
    cd py-c3d
    poetry install

This will create a new virtual environment with all the required dependency and `c3d` in develop mode.

Tests
~~~~~

To run tests available in the test folder, following command can be run from the root of the package directory::

    python -m unittest discover .

Test scripts will automatically download test files from `c3d.org`_.

.. _c3d.org: https://www.c3d.org/sampledata.html

Caveats
-------

The package is tested against the available `software examples`_ but may still not support
every possible format. For example, parameters serialized in multiple parameters
are not handled automatically (such as a LABELS field stored in both POINT:LABELS and
POINT:LABELS2). Reading and writing files from a big-endian system is also not supported.

Tests are currently only run on Windows, which means that Linux and Mac users may
experience some issues. If you experience issues with a file or feature, feel free
to post an issue (preferably by including example file/code/python exception)
or make a pull request!

The package is Python only, support for other languages is available in other packages, for example see `ezc3d`_.

.. _software examples: https://www.c3d.org/sampledata.html
.. _ezc3d: https://github.com/pyomeca/ezc3d
