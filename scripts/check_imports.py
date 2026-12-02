"""Check that all imports work as expected in the built package."""

from pprint import pprint

import tlr

pprint(vars(tlr))  # ruff:ignore[p-print]
