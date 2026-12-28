[![PyPI version](https://img.shields.io/pypi/v/ismain.svg)](https://pypi.org/project/ismain/)
[![PyPI downloads](https://img.shields.io/pypi/dm/ismain)](https://pypi.org/project/ismain/)
[![codecov](https://codecov.io/github/jamesabel/ismain/graph/badge.svg?token=TWQPSUEX5S)](https://codecov.io/github/jamesabel/ismain)
[![License](https://img.shields.io/github/license/jamesabel/ismain)](https://github.com/OWNER/REPO/blob/master/LICENSE)
[![Supported Python versions](https://img.shields.io/badge/python-%3E%3D3.10-blue)](https://www.python.org/)
[![Dependabot status](https://img.shields.io/badge/dependabot-up%20to%20date-brightgreen)](https://github.com/jamesabel/ismain/security/dependabot)

# Installation

`pip install ismain`

# Usage

```python
from ismain import is_main

# Equivalent to if __name__ == "__main__":
if is_main():
    print("Hello from main.")
```

You can also use `@is_main` on a function that takes no required arguments.
When you run the script, the function runs as soon as it is defined.
Importing the module leaves the function available without calling it.

```python
from ismain import is_main

@is_main
def greet():
    print("Hello from main.")
```

# Overhead

The `ismain` function introduces some overhead compared to the native Python `if __name__ == "__main__":` construct.
However, the absolute overhead is on the order of 10s of milliseconds on modern hardware, so it's generally negligible 
for many applications.

See the [benchmark results](benchmark/benchmark_results.md) for more details.
