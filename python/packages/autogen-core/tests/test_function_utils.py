import pytest

from autogen_core._function_utils import get_function_schema


def test_get_function_schema_raises_type_error_for_unannotated_required_param() -> None:
    def unannotated(x) -> str:  # type: ignore[no-untyped-def]
        return str(x)

    with pytest.raises(TypeError, match="without default values must be annotated"):
        get_function_schema(unannotated, description="test")


def test_get_function_schema_allows_unannotated_param_with_default() -> None:
    def with_default(a: int, b="default") -> str:  # type: ignore[no-untyped-def]
        return f"{a}:{b}"

    schema = get_function_schema(with_default, description="test")
    assert schema["function"]["parameters"]["required"] == ["a"]
    assert "a" in schema["function"]["parameters"]["properties"]
