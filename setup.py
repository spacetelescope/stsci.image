import sysconfig

from numpy import get_include as np_include
from setuptools import Extension, setup

WITH_LIMITED_API = not bool(sysconfig.get_config_var("Py_GIL_DISABLED"))

MACROS = []
SETUPTOOLS_OPTIONS = {}

if WITH_LIMITED_API:
    MACROS.append(("Py_LIMITED_API", 0x03090000))  # PY_VERSION_HEX for 3.9
    SETUPTOOLS_OPTIONS["bdist_wheel"] = {"py_limited_api": "cp39"}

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
