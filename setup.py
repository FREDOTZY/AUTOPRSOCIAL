import os
import sys
from setuptools import Extension, setup

if os.name == "nt":
    extra_compile_args = ["/O2", "/std:c++17", "/GL"]
    extra_link_args = ["/LTCG"]
elif sys.platform == "darwin":
    extra_compile_args = [
        "-O3",
        "-std=c++17",
        "-fvisibility=hidden",
        "-fvisibility-inlines-hidden",
        "-fno-ident",
        "-Wno-unused-function",
        "-Wno-unreachable-code",
    ]
    extra_link_args = []
else:
    extra_compile_args = [
        "-O3",
        "-std=c++17",
        "-fvisibility=hidden",
        "-fvisibility-inlines-hidden",
        "-fno-rtti",
        "-fno-ident",
        "-Wno-unused-function",
        "-Wno-unreachable-code",
    ]
    extra_link_args = ["-s"]

# Mode 1: Jika sudah ada botprsocial.cpp (siap distribusi tanpa source .pyx)
if os.path.isfile("botprsocial.cpp"):
    ext_modules = [
        Extension(
            name="botprsocial",
            sources=["botprsocial.cpp"],
            depends=["botprsocial/_guard.hpp"],
            language="c++",
            include_dirs=[".", "botprsocial"],
            extra_compile_args=extra_compile_args,
            extra_link_args=extra_link_args,
        )
    ]
# Mode 2: Build dari source Cython (botprsocial/botprsocial.pyx + _guard.hpp)
else:
    from Cython.Build import cythonize

    ext_modules = cythonize(
        [
            Extension(
                name="botprsocial",
                sources=["botprsocial/botprsocial.pyx"],
                depends=["botprsocial/_guard.hpp"],
                language="c++",
                include_dirs=["botprsocial"],
                extra_compile_args=extra_compile_args,
                extra_link_args=extra_link_args,
            )
        ],
        compiler_directives={"language_level": "3"},
    )

setup(
    name="botprsocial",
    version="4.1.0",
    ext_modules=ext_modules,
)
