#!/bin/python

import decimal, pathlib

for file in sorted(pathlib.Path().iterdir()):
    if file.stem == 'show':
        continue

    if not file.is_file():
        continue

    print(file.stem.rjust(30), '\t', len(decimal.Decimal(file.read_text()).as_tuple().digits))
