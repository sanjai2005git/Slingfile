|  |version| |python| |license|

.. |version| image:: https://img.shields.io/badge/version-2.2.1-blue.svg
    :alt: Version

.. |python| image:: https://img.shields.io/badge/python-3.6+-brightgreen.svg
    :alt: Python version

.. |license| image:: https://img.shields.io/badge/license-MIT-green.svg
    :alt: License

Quick links
===========

- `Documentation`_
- `What's new`_

About
=====

Python FTP server library provides a high-level portable interface to easily
write very efficient, scalable and asynchronous FTP servers with Python. It is
the most complete `RFC-959`_ FTP server implementation available for the
`Python`_ programming language.

Features
========

- Extremely **lightweight**, **fast** and **scalable**.
- Uses ``epoll()`` / ``kqueue()`` / ``select()`` to handle concurrency
  asynchronously.
- Multi-thread / multi-process concurrency models available.
- Portable: entirely written in pure Python.
- Supports **FTPS** (`RFC-4217`_), **IPv6** (`RFC-2428`_), **Unicode** file
  names (`RFC-2640`_), **MLSD/MLST** commands (`RFC-3659`_).
- Support for virtual users and virtual filesystem.
- Flexible system of "authorizers" able to manage both "virtual" and
  "real" users on both UNIX and Windows.

Command line usage
==================

Start an anonymous FTP server on port 2121:

.. code-block:: sh

    $ python3 -m Slingfile
    [I 2024-06-23 13:49:35] >>> starting FTP server on 0.0.0.0:2121, pid=763634 <<<

Same but with write permissions:

.. code-block:: sh

    $ python3 -m Slingfile --write
    [I 2024-06-23 13:49:35] >>> starting FTP server on 0.0.0.0:2121, pid=763641 <<<

API usage
=========

.. code-block:: python

    >>> from Slingfile.authorizers import DummyAuthorizer
    >>> from Slingfile.handlers import FTPHandler
    >>> from Slingfile.servers import FTPServer
    >>>
    >>> authorizer = DummyAuthorizer()
    >>> authorizer.add_user("user", "12345", "/home/user", perm="elradfmwMT")
    >>> authorizer.add_anonymous("/home/nobody")
    >>>
    >>> handler = FTPHandler
    >>> handler.authorizer = authorizer
    >>>
    >>> server = FTPServer(("127.0.0.1", 21), handler)
    >>> server.serve_forever()

.. _`Documentation`: https://slingfile.readthedocs.io
.. _`Python`: https://www.python.org/
.. _`RFC-2428`: https://datatracker.ietf.org/doc/html/rfc2428
.. _`RFC-2640`: https://datatracker.ietf.org/doc/html/rfc2640
.. _`RFC-3659`: https://datatracker.ietf.org/doc/html/rfc3659
.. _`RFC-4217`: https://datatracker.ietf.org/doc/html/rfc4217
.. _`RFC-959`: https://datatracker.ietf.org/doc/html/rfc959.html
.. _`What's new`: https://github.com/sanjai2005git/Slingfile/blob/master/HISTORY.rst
