#!/usr/bin/env python3

# Copyright (C) 2024 Slingfile Team <team@slingfile.dev>.
# Use of this source code is governed by MIT license that can be
# found in the LICENSE file.

"""
A FTP server which handles every connection in a separate thread.
Useful if your handler class contains blocking calls or your
filesystem is too slow.
"""

from Slingfile.authorizers import DummyAuthorizer
from Slingfile.handlers import FTPHandler
from Slingfile.servers import ThreadedFTPServer


def main():
    authorizer = DummyAuthorizer()
    authorizer.add_user("user", "12345", ".")
    handler = FTPHandler
    handler.authorizer = authorizer
    server = ThreadedFTPServer(("", 2121), handler)
    server.serve_forever()


if __name__ == "__main__":
    main()
