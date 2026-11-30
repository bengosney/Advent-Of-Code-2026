# Standard Library
from collections.abc import Callable


class CachingDict[K, T](dict[K, T]):
    """A dict that builds missing values from their key with `cache_factory`."""

    def __init__(self, cache_factory: Callable[[K], T]) -> None:
        super().__init__()
        self.cache_factory = cache_factory

    def __missing__(self, key: K) -> T:
        self[key] = value = self.cache_factory(key)
        return value


def test_caching_dict() -> None:
    test_dict = CachingDict[str, str](lambda key: f"{key}-{key}")
    assert test_dict["test"] == "test-test"
    assert dict(test_dict) == {"test": "test-test"}
