from enum import IntEnum

class BiomeType(IntEnum):
    WATER = 0
    SAND = 1
    PLAIN = 2
    HILL = 3
    FOREST1 = 4
    JUNGLE1 = 5
    JUNGLE2 = 6
    ROCK1 = 7
    SNOW1 = 8
    BEACH = 9
    FOREST2 = 10
    CANYON = 11
    PLATO = 12
    ROCK2 = 13
    SNOW2 = 14    


BIOME_COLORS = {
    BiomeType.WATER:  (68, 68, 122),
    BiomeType.SAND:   (240, 210, 160),
    BiomeType.BEACH: (160, 144, 119),
    BiomeType.PLAIN: (201, 210, 155),
    BiomeType.HILL: (136, 170, 85),
    BiomeType.FOREST1: (85, 153, 68),
    BiomeType.FOREST2: (103, 148, 89),
    BiomeType.JUNGLE1: (51, 119, 85),
    BiomeType.JUNGLE2: (68, 136, 85),
    BiomeType.CANYON: (136, 153, 119),
    BiomeType.PLATO: (153, 170, 119),
    BiomeType.ROCK1: (85, 85, 85),
    BiomeType.ROCK2: (136, 136, 136),
    BiomeType.SNOW1: (187, 187, 170),
    BiomeType.SNOW2: (221, 221, 228)
}
