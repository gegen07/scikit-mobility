"""A toolbox for analyzing and processing mobility data."""

__version__ = "1.3.0"

# Patch pandas before submodules run groupby.apply.
from .utils import pandas_compat as _pandas_compat  # noqa: F401

from .core.flowdataframe import FlowDataFrame  # noqa
from .core.trajectorydataframe import TrajDataFrame  # noqa
from .io.file import read, write  # noqa
