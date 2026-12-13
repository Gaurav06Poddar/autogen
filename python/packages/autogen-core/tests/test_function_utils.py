from functools import partial

from autogen_core._function_utils import get_typed_return_annotation


def _add(a: int, b: int) -> int:
    return a + b


def _unannotated_return(a: int):  # type: ignore[no-untyped-def]
    return a


def test_get_typed_return_annotation_supports_partial() -> None:
    p = partial(_add, 1)
    assert get_typed_return_annotation(p) is int

    p_unannotated = partial(_unannotated_return, 1)
    assert get_typed_return_annotation(p_unannotated) is None
