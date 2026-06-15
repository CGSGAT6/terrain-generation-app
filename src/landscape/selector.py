from __future__ import annotations

import numpy as np


class Selector:

    def __init__(self, default=None):
        self._points: list[tuple[float, object]] = []
        self._default = default

    def insert(self, threshold: float, value: object) -> Selector:
        self._points.append((threshold, value))
        self._points.sort(key=lambda x: x[0])
        return self

    def __getitem__(self, key: float) -> object:
        for threshold, value in self._points:
            if key <= threshold:
                return value
        return self._default

    def __repr__(self) -> str:
        return f"Selector(default={self._default!r}, points={self._points!r})"


def apply_selector_to_arrays(selector: Selector,
                              height_2d: np.ndarray,
                              moisture_2d: np.ndarray) -> np.ndarray:
    H, W = height_2d.shape
    result = np.zeros((H, W), dtype=np.uint8)
    for y in range(H):
        for x in range(W):
            layer = selector[height_2d[y, x]]
            if isinstance(layer, Selector):
                result[y, x] = layer[moisture_2d[y, x]]
            else:
                result[y, x] = layer
    return result


def _make_default_selector(
    sea_level: float = 0.13,
) -> Selector:
    from .biome import BiomeType

    s0 = Selector(BiomeType.SNOW2)
    s0.insert(0.6, BiomeType.SNOW1)
    s0.insert(0.3, BiomeType.ROCK2)
    s0.insert(0.18, BiomeType.ROCK1)

    s1 = Selector(BiomeType.PLATO)
    s1.insert(0.7, BiomeType.CANYON)
    s1.insert(0.35, BiomeType.PLAIN)

    s2 = Selector(BiomeType.JUNGLE2)
    s2.insert(0.8, BiomeType.FOREST2)
    s2.insert(0.55, BiomeType.HILL)
    s2.insert(0.15, BiomeType.PLAIN)

    s3 = Selector(BiomeType.JUNGLE1)
    s3.insert(0.65, BiomeType.FOREST1)
    s3.insert(0.4, BiomeType.HILL)
    s3.insert(0.15, BiomeType.SAND)

    s4 = Selector(BiomeType.BEACH)

    s5 = Selector(BiomeType.WATER)

    d = {
        0.8 : s1,
        0.61 : s2,
        0.35 : s3,
    }

    height_sel: Selector = Selector(
        s0
    )

    for key, val in d.items():
        if key > sea_level:
            height_sel.insert(key, val)
    
    height_sel.insert(sea_level, s4)

    height_sel.insert(sea_level - 0.03, s5)

    return height_sel
