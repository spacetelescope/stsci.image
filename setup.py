import sys
import sysconfig

from numpy import get_include as np_include
from setuptools import Extension, setup

BEFORE_PYTHON_315 = sys.version_info < (3, 15, 0, "final", 0)
WITH_LIMITED_API = sys.version_info >= (3, 9, 0, "final", 0) and not (
    BEFORE_PYTHON_315 and bool(sysconfig.get_config_var("Py_GIL_DISABLED"))
)

MACROS = []
SETUPTOOLS_OPTIONS = {}

if WITH_LIMITED_API:
    MACROS.append(("Py_LIMITED_API", 0x03090000))  # PY_VERSION_HEX for 3.9
    MACROS.append(
         (
             "Py_LIMITED_API",
             0x03090000  # PY_VERSION_HEX for 3.9
             if BEFORE_PYTHON_315
             else 0x030F0000,  # PY_VERSION_HEX for 3.15
         )
     )
    SETUPTOOLS_OPTIONS["bdist_wheel"] = {
        "py_limited_api": "cp39" if BEFORE_PYTHON_315 else "cp315"
    }

ext_modules = [
    Extension(
        "stsci.image._combine",
        ["src/_combinemodule.c"],
        include_dirs=[np_include()],
        define_macros=MACROS,
        py_limited_api=WITH_LIMITED_API,
    ),
]

setup(
    ext_modules=ext_modules,
    options=SETUPTOOLS_OPTIONS,
)
