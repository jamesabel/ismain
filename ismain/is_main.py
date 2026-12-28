import inspect
from typing import Callable, TypeVar, overload

_F = TypeVar("_F", bound=Callable[[], object])


@overload
def is_main() -> bool: ...


@overload
def is_main(func: _F) -> _F: ...


def is_main(func: _F | None = None) -> bool | _F:
    """Check whether the caller is running as __main__.

    As a decorator, call the function only when running as __main__ and
    return the original function in either case.
    """
    running_as_main = inspect.stack()[1].frame.f_locals.get("__name__") == "__main__"
    if func is None:
        return running_as_main
    if running_as_main:
        func()
    return func
