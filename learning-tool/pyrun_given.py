# -*- coding: utf-8 -*-
# pyrun_given.py : written by `python pyrun.py --pins DIR` from the files of Pyodide 314.0.8; not changed by hand.
# What the tool's page checks the five files against that a reader hands to it (see pyrun.py), and what Pyodide
# is told about the three packages among them (their entries of Pyodide's own lock file).
GIVEN = {
 "files": [
  {
   "name": "pyodide.asm.wasm",
   "sha256": "e14d49ceca9b4a0e274ea918f3a898de2d3880b6e5573a6cfe1a2267ecc70329",
   "size": 9597892
  },
  {
   "name": "python_stdlib.zip",
   "sha256": "2bd3394a145bfbbe5bbc9d9d6ab9136abbb986c6fef6c142b3a2962227aa5c28",
   "size": 2545550
  },
  {
   "name": "numpy-2.4.6-cp314-cp314-pyemscripten_2026_0_wasm32.whl",
   "sha256": "a292c1f5d7d8a2208cd5e94fc467604c131cabcd2fc14fed6eefde121e7fabdf",
   "size": 2960568
  },
  {
   "name": "pillow-12.2.0-cp314-cp314-pyemscripten_2026_0_wasm32.whl",
   "sha256": "e29838b7a756e4ee0f27a9cfa9a387ee0dfa2e9dd44be2dd595130b9f9d93ac3",
   "size": 1037806
  },
  {
   "name": "scipy-1.18.0-cp314-cp314-pyemscripten_2026_0_wasm32.whl",
   "sha256": "17ee329a957863516d1bb6a6aaa0c60576fac027e9cd3d43de27f58b5b599b50",
   "size": 14029750
  }
 ],
 "lock": {
  "info": {
   "abi_version": "2026_0",
   "arch": "wasm32",
   "platform": "emscripten_5_0_3",
   "python": "3.14.2"
  },
  "packages": {
   "numpy": {
    "depends": [],
    "file_name": "numpy-2.4.6-cp314-cp314-pyemscripten_2026_0_wasm32.whl",
    "imports": [
     "numpy"
    ],
    "install_dir": "site",
    "name": "numpy",
    "package_type": "package",
    "sha256": "a292c1f5d7d8a2208cd5e94fc467604c131cabcd2fc14fed6eefde121e7fabdf",
    "tool": {},
    "unvendored_tests": False,
    "version": "2.4.6"
   },
   "pillow": {
    "depends": [],
    "file_name": "pillow-12.2.0-cp314-cp314-pyemscripten_2026_0_wasm32.whl",
    "imports": [
     "PIL"
    ],
    "install_dir": "site",
    "name": "Pillow",
    "package_type": "package",
    "sha256": "e29838b7a756e4ee0f27a9cfa9a387ee0dfa2e9dd44be2dd595130b9f9d93ac3",
    "tool": {},
    "unvendored_tests": False,
    "version": "12.2.0"
   },
   "scipy": {
    "depends": [
     "numpy"
    ],
    "file_name": "scipy-1.18.0-cp314-cp314-pyemscripten_2026_0_wasm32.whl",
    "imports": [
     "scipy"
    ],
    "install_dir": "site",
    "name": "scipy",
    "package_type": "package",
    "sha256": "17ee329a957863516d1bb6a6aaa0c60576fac027e9cd3d43de27f58b5b599b50",
    "tool": {},
    "unvendored_tests": True,
    "version": "1.18.0"
   }
  }
 },
 "packages": [
  "numpy",
  "pillow",
  "scipy"
 ],
 "place": "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/",
 "version": "314.0.8"
}
