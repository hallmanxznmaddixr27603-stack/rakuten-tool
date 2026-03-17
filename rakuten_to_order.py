name: Build EXE

on:
  push:

jobs:
  build:
    runs-on: windows-latest

    steps:
    - uses: actions/checkout@v3

    - name: Install Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'

    - name: Install deps
      run: pip install pandas openpyxl pyinstaller

    - name: Build exe
      run: pyinstaller -F rakuten_to_order.py

    - name: Upload EXE
      uses: actions/upload-artifact@v3
      with:
        name: exe
        path: dist/*.exe
