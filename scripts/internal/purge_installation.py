#!/usr/bin/env python3

# Copyright (C) 2024 Slingfile Team <team@slingfile.dev>.
# Use of this source code is governed by MIT license that can be
# found in the LICENSE file.

"""
Purge Slingfile installation by removing Slingfile-related files and
directories found in site-packages directories. This is needed mainly
because sometimes "import Slingfile" imports a leftover installation
from site-packages directory instead of the main working directory.
"""

import os
import shutil
import site

PKGNAME = "Slingfile"


def rmpath(path):
    if os.path.isdir(path):
        print("rmdir " + path)
        shutil.rmtree(path)
    else:
        print("rm " + path)
        os.remove(path)


def main():
    locations = [site.getusersitepackages()]
    locations.extend(site.getsitepackages())
    for root in locations:
        if os.path.isdir(root):
            for name in os.listdir(root):
                if PKGNAME in name:
                    abspath = os.path.join(root, name)
                    rmpath(abspath)


main()
