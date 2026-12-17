#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    for word in sys.argv[1:]:
        if word[-3:].find("ism") == -1:
            print(word + "ism")
else:
    print("none")
