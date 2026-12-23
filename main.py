from consts import *

import math
import random
import typing

from dataclasses import dataclass
from PIL import Image

random.seed(25565)


def clamp(x, a, b):
    return a if x < a else (b if x > b else x)


def random_latitude():
    return round(56.9774696 * math.asin(random.uniform(-1.0, 1.0)))


def random_longitude():
    return round(random.uniform(-179.49, 180.49))


@dataclass
class MineralType:
    name: str
    category: str
    value: int
    density: int  # kg/m^3


mineral_types = {}

mineral_value_map = {
    'Common': 1,
    'Corrosive': 2,
    'Base Metal': 3,
    'Noble Gas': 4,
    'Rare Earth': 5,
    'Precious': 6,
    'Radioactive': 8,
    'Exotic': 25,
}


@dataclass
class LifeformType:
    name: str
    behaviour: str
    intelligence: int
    value: int
    health: int
    speed: int
    danger: int


lifeform_types = []
lifeform_type_map = {}

lifeform_behaviour_map = {
    'Sessile': 's',
    'Wanderer': 'w',
    'Coward': 'c',
    'Hunter': 'h',
}

lifeform_intelligence_map = {
    'N/A': 0,
    'Low': 1,
    'Moderate': 2,
    'High': 3,
}

lifeform_speed_map = {
    'Static': 0,
    'Slow': 1,
    'Med': 2,
    'Fast': 3,
}

lifeform_danger_map = {
    'Harmless': 0,
    'Low': 1,
    'Moderate': 2,
    'EXTREME': 3,
}


def get_planet_lifeform_types(count):
    types = []
    for _ in range(count):
        lifeform_type = random.choice(lifeform_types)
        while lifeform_type.name == 'Evil One'\
                or lifeform_type.name == 'Brainbox Bulldozers'\
                or lifeform_type.name == 'ZEX\'s Beauty':
            lifeform_type = random.choice(lifeform_types)
        types.append(lifeform_type)
    return types


@dataclass
class PlanetType:
    name: str
    size: str
    surface: str
    color: str
    tectonics: tuple[int, int]
    density: tuple[float, float]  # g/cm^3
    weather: tuple[int, int]
    minerals: list


planet_types = []
planet_type_map = {}


def get_planet_type():
    planet_type = random.choice(planet_types)
    if planet_type.name == 'Emerald' or planet_type.name == 'Ruby' or planet_type.name == 'Sapphire':
        if random.getrandbits(1):
            planet_type = random.choice(planet_types)

    while planet_type.name == 'Rainbow' or planet_type.name == 'Shattered':
        planet_type = random.choice(planet_types)

    return planet_type


def get_moon_type():
    moon_type = random.choice(planet_types)
    if moon_type.name == 'Emerald' or moon_type.name == 'Ruby' or moon_type.name == 'Sapphire':
        if random.getrandbits(1):
            moon_type = random.choice(planet_types)

    while moon_type.size == 'l' or moon_type.name == 'Rainbow' or moon_type.name == 'Shattered':
        moon_type = random.choice(planet_types)

    return moon_type


planet_size_map = {
    'Small': 's',
    'Large': 'm',
    'Giant': 'l',
}

planet_surface_map = {
    'Cratered': 'Cratered',
    'Topo': 'Smooth',
    'Gas': 'Gaseous',
}

planet_color_map = {
    'Blue': 'b',
    'Cyan': 'c',
    'Green': 'g',
    'Orange': 'o',
    'Purple': 'p',
    'Red': 'r',
    'Violet': 'v',
    'White': 'w',
    'Yellow': 'y',
    'Various': 'various',
    'Rainbow': 'rainbow',
}

planet_tectonics_map = {
    'No': (1, 1),
    'Low': (2, 3),
    'Med': (4, 5),
    'High': (6, 7),
    'Super': (8, 8),
}

planet_density_map = {
    'Gas': (0.5, 1.5),
    'Light': (1.75, 3.25),
    'Low': (2.75, 4.25),
    'Normal': (3.75, 5.25),
    'High': (4.75, 6.25),
    'Super': (5.75, 7.25),
}

planet_weather_map = {
    'Nothing': (1, 1),
    'Light': (2, 3),
    'Medium': (4, 5),
    'Heavy': (6, 7),
    'Super Thick': (8, 8),
}


def parse_planet_minerals(part):
    minerals = []
    infos = part.split(', ')
    for info in infos:
        name, amount = info.split('(')
        desc = amount[:-1]
        mineral_type = mineral_types[name.strip()]
        mineral_quantity = planet_mineral_quantity_map[desc]
        mineral_quality = planet_mineral_quality_map[desc]
        minerals.append((mineral_type, mineral_quantity, mineral_quality))
    return minerals


star_color_map = {
    'Red': 'r',
    'Orange': 'o',
    'Yellow': 'y',
    'Green': 'g',
    'White': 'w',
    'Blue': 'b',
}

# star_mid_colors = ['o', 'y', 'w']


def get_star_color(c):
    # return random.choice(star_mid_colors) if c == 'Green' else star_color_map[c]
    return star_color_map[c]


star_temperature_map = {
    'r': (2100.0, 3699.9),
    'o': (3800.0, 4899.9),
    'y': (5000.0, 6299.9),
    'g': (5500.0, 5999.9),
    'w': (6700.0, 10199.9),
    'b': (11400.0, 78399.9),
}

star_size_map = {
    'Dwarf': 's',
    'Giant': 'm',
    'Super-Giant': 'l',
}

star_radius_map = {
    's': (0.25, 8.0),
    'm': (18.0, 160.0),
    'l': (600.0, 1550.0),
}


def get_star_luminosity(temperature, radius):
    t2 = temperature * temperature
    solar_radius = radius * SOLAR_RADIUS_M
    return 4.0 * math.pi * STEFAN_BOLTZMANN_W_M2_K4 * t2 * t2 * solar_radius * solar_radius


def get_star_mass(luminosity):
    solar_luminosity = luminosity / SOLAR_LUMINOSITY_W
    return 0.772551 * solar_luminosity ** 0.3 + 0.0000503279 * math.sqrt(solar_luminosity) +\
        3.125e-5 * solar_luminosity * math.tanh(1e-7 * solar_luminosity)


system_planet_max_count_map = {
    's': 9,
    'm': 9,
    'l': 9,
}

system_planet_chance_map = {
    's': 0.6,
    'm': 0.8,
    'l': 1.0,
}


def get_planet_tectonics_modifier(i):
    return random.randint(0, (8 - i) // 4)


def get_planet_weather_modifier(i):
    return random.randint(0, i // 4)


def get_planet_orbit(star_radius, i):
    j = i + 1.0
    z = 0.05 / j
    return 0.05 * j * j * j * (1.0 + random.uniform(-z, z)) * math.sqrt(star_radius)


def get_moon_orbit(planet_radius, j):
    k = j + 1.0
    z = 0.075 / k
    return 15.0 * k * k * (1.0 + random.uniform(-z, z)) * planet_radius ** 0.125


def get_planet_atmosphere(weather):
    if weather == 1:
        return 0.0
    f = weather - 1.5
    f = random.uniform(f - 0.5, f + 0.5)
    return 2.0 * f * f


def get_planet_temperature(luminosity, orbit, atmosphere):
    orbit_m = orbit * AU_M
    t4 = luminosity / (16.0 * math.pi * STEFAN_BOLTZMANN_W_M2_K4 * orbit_m * orbit_m)
    modifier = 5.522
    if atmosphere < 126.0:
        modifier = 0.1485 * atmosphere ** (1.1185 - math.log1p(0.04 * math.sqrt(atmosphere)))
    if modifier > 1.0:
        modifier = math.sqrt(modifier)
    return math.sqrt(math.sqrt(t4 * (1.0 + modifier)))


planet_radius_map = {
    's': (0.16, 0.38),
    'm': (0.62, 2.2),
    'l': (3.4, 14.8),
}

moon_radius_modifier_map = {
    's': (0.08, 0.24),
    'm': (0.24, 0.72),
}


def get_moon_radius(size, planet_radius):
    return random.uniform(*moon_radius_modifier_map[size]) * planet_radius


def get_planet_mass(density, radius):
    return (density / EARTH_DENSITY_G_CM3) * radius * radius * radius


def get_planet_day(weather, mass):
    z = 0.0232174 + mass ** -0.298527
    return 0.5 * (z + max(0.0, random.gauss(weather, weather)) ** min(z, 2.0))


def get_planet_tilt():
    return int(random.gauss(0.0, 180.0)) % 180


def get_moon_tilt(planet_tilt):
    return int(random.gauss(planet_tilt, 180.0)) % 180


def get_planet_fuel_use(type_name, radius, mass):
    f = 0.5 * math.sqrt(mass / radius)
    if type_name == 'Magnetic':
        f *= 2.0
    return f


def get_planet_lifeform_quantity(atmosphere, temperature):
    if atmosphere > 0.0 and temperature > 283.0:
        a = min(atmosphere, 1.0 / atmosphere) - 0.025
        b = math.log(1.0 + 80.1711 * temperature)
        if a > 0 and temperature < 284.197 + 3.60038 * b * b:
            a *= 20.0
            if a < 1.0:
                return 1 if a > 2.0 * random.random() else 0
            else:
                return random.randint(0, int(a))
    return 0


def get_planet_lifeforms(atmosphere, temperature):
    lifeforms = []
    lifeform_quantity = get_planet_lifeform_quantity(atmosphere, temperature)
    planet_lifeform_types = get_planet_lifeform_types(1 + int(math.sqrt(lifeform_quantity)))
    for _ in range(lifeform_quantity):
        lifeforms.append(random.choice(planet_lifeform_types))
    return lifeforms


moon_max_count_map = {
    's': 1,
    'm': 2,
    'l': 4,
}

moon_chance_map = {
    's': 0.4,
    'm': 0.6,
    'l': 0.8,
}

moon_size_map = {
    's': ['s'],
    'm': ['s', 'm'],
}

planet_mineral_quantity_map = {
    'Trace': (0, 1),
    'Light': (0, 4),
    'Medium': (0, 4),
    'Heavy': (0, 4),
    'Huge': (0, 8),
}

planet_mineral_quality_map = {
    'Trace': (1, 10),
    'Light': (1, 10),
    'Medium': (6, 15),
    'Heavy': (11, 20),
    'Huge': (11, 20),
}

system_mineral_bonus_map = {
    's': (0, 2),
    'm': (2, 6),
    'l': (6, 10),
}


@dataclass
class PlanetData:
    number: int
    type_name: str
    surface: str
    orbit: float  # AU for planets, Earth radii for moons
    atmosphere: float  # atm
    temperature: float  # K
    weather: int  # 1 to 8 inclusive
    tectonics: int  # 1 to 8 inclusive
    mass: float  # Earth masses
    radius: float  # Earth radii
    gravity: float  # Relative to EARTH_SURFACE_GRAVITY_M_S2
    day: float  # Earth days
    tilt: float  # Degrees
    fuel_use: float
    minerals: list
    lifeforms: list
    moons: list
    direction: int
    initial_angle: float  # Radians
    inhabitants: list
    shielded: bool
    starbase: bool
    artifacts: list
    sites: list
    encounters: list


@dataclass
class SystemData:
    name: str
    x: str
    y: str
    color: str
    temperature: float
    size: str
    radius: float
    luminosity: float
    mass: float
    rotation: int
    planets: list
    encounters: list


def planet_str(p, is_moon):
    minerals = ';;'.join([f'{m[0].name},{m[1]},{m[2]},{m[3]}' for m in p.minerals])
    lifeforms = ';;'.join([f'{life.name}' for life in p.lifeforms])
    moons = '' if is_moon else '^^'.join([planet_str(m, True) for m in p.moons])
    s = '::' if is_moon else '??'
    inhabitants = ';;'.join(p.inhabitants)
    artifacts = ';;'.join(p.artifacts)
    sites = ';;'.join(p.sites)
    encounters = ';;'.join(p.encounters)
    return f'{p.number}{s}{p.type_name}{s}{p.surface}{s}{p.orbit}{s}{p.atmosphere}{s}{p.temperature}{s}{p.weather}{s}'\
           f'{p.tectonics}{s}{p.mass}{s}{p.radius}{s}{p.gravity}{s}{p.day}{s}{p.tilt}{s}{p.fuel_use}{s}'\
           f'{minerals}{s}{lifeforms}{s}{moons}{s}{p.direction}{s}{p.initial_angle}{s}'\
           f'{inhabitants}{s}{int(p.shielded)}{s}{int(p.starbase)}{s}{artifacts}{s}{sites}{s}{encounters}'


def get_planet(is_moon, i, star_size, star_radius, star_luminosity, system_rotation,
               radius=None, tilt=None, type_name=None, orbit=None, moon_count=None, stats=None):
    if type_name is None:
        planet_type = get_moon_type() if is_moon else get_planet_type()
    else:
        planet_type = planet_type_map[type_name]
    type_name = planet_type.name
    size = random.choice(moon_size_map[planet_type.size]) if is_moon else planet_type.size
    surface = planet_type.surface
    # color = planet_type.color
    tectonics = random.randint(*planet_type.tectonics)
    density = random.uniform(*planet_type.density)
    weather = random.randint(*planet_type.weather)

    tectonics += get_planet_tectonics_modifier(i)
    tectonics = clamp(tectonics, 1, 8)
    weather += get_planet_weather_modifier(i)
    weather = clamp(weather, 1, 8)

    if orbit is None:
        orbit = get_planet_orbit(star_radius, i)
    if radius is None:
        radius = random.uniform(*planet_radius_map[size])
    elif is_moon:
        radius = get_moon_radius(size, radius)
    direction = -system_rotation if random.getrandbits(3) == 0 else system_rotation

    atmosphere = get_planet_atmosphere(weather)
    temperature = get_planet_temperature(
        star_luminosity, orbit, atmosphere
    )
    day = None
    if stats is not None:
        density, radius, atmosphere, temperature, weather, tectonics, day, tilt = stats
    mass = get_planet_mass(density, radius)
    gravity = mass / (radius * radius)
    if day is None:
        day = get_planet_day(weather, mass)
    if stats is None:
        if tilt is None:
            tilt = get_planet_tilt()
        else:
            tilt = get_moon_tilt(tilt)

    initial_angle = random.uniform(0.0, 6.28318530718)
    fuel_use = get_planet_fuel_use(type_name, radius, mass)

    minerals = []
    for mineral_type, mineral_quantity, mineral_quality in planet_type.minerals:
        for _ in range(random.randint(*mineral_quantity)):
            quality = random.randint(*mineral_quality)
            quality += random.randint(*system_mineral_bonus_map[star_size])
            latitude = random_latitude()
            longitude = random_longitude()
            minerals.append((mineral_type, quality, latitude, longitude))

    lifeforms = get_planet_lifeforms(atmosphere, temperature)

    moons = []
    if not is_moon:
        moon_probability = moon_chance_map[size]
        max_moon_count = moon_max_count_map[size]
        if moon_count is not None:
            max_moon_count = moon_count
        for j in range(max_moon_count):
            if moon_count is not None or random.random() < moon_probability:
                moon = get_planet(True, i, star_size, star_radius, star_luminosity, system_rotation, radius, tilt)
                moon.number = j
                moon.orbit = get_moon_orbit(radius, j)
                moons.append(moon)

    return PlanetData(
        0, type_name, surface,
        orbit, atmosphere, temperature, weather, tectonics, mass, radius, gravity, day, tilt,
        fuel_use, minerals, lifeforms,
        moons, direction, initial_angle,
        [], False, False, [], [], []
    )


def move_planet(planet, orbit):
    temperature_scale = math.sqrt(planet.orbit / orbit)
    planet.orbit = orbit
    for world in [planet] + planet.moons:
        world.temperature *= temperature_scale
        world.lifeforms = get_planet_lifeforms(world.atmosphere, world.temperature)


def overwrite_planet(system, number, type_name=None, orbit=None, moon_count=None, stats=None):
    while len(system.planets) < number:
        i = len(system.planets)
        new_orbit = get_planet_orbit(system.radius, i)
        if system.planets:
            new_orbit = max(new_orbit, system.planets[-1].orbit * 1.5)
        system.planets.append(
            get_planet(False, i, system.size, system.radius, system.luminosity, system.rotation, orbit=new_orbit)
        )

    planet = system.planets[number - 1]
    if type_name is not None:
        if orbit is None:
            orbit = planet.orbit
        if moon_count is None:
            moon_count = len(planet.moons)
        planet = get_planet(
            False, number - 1, system.size, system.radius, system.luminosity, system.rotation,
            type_name=type_name, orbit=orbit, moon_count=moon_count, stats=stats
        )
        system.planets[number - 1] = planet

    for i in range(number - 2, -1, -1):
        if system.planets[i].orbit >= system.planets[i + 1].orbit:
            move_planet(system.planets[i], system.planets[i + 1].orbit / 1.5)
    for i in range(number, len(system.planets)):
        if system.planets[i].orbit <= system.planets[i - 1].orbit:
            move_planet(system.planets[i], system.planets[i - 1].orbit * 1.5)
    return planet


def overwrite_moon(system, planet_number, number, type_name=None, stats=None):
    planet = overwrite_planet(system, planet_number)
    while len(planet.moons) < number:
        moon = get_planet(
            True, planet_number - 1, system.size, system.radius, system.luminosity, system.rotation,
            planet.radius, planet.tilt, orbit=planet.orbit
        )
        moon.orbit = get_moon_orbit(planet.radius, len(planet.moons))
        planet.moons.append(moon)
    moon = planet.moons[number - 1]
    if type_name is not None:
        orbit = moon.orbit
        moon = get_planet(
            True, planet_number - 1, system.size, system.radius, system.luminosity, system.rotation,
            planet.radius, planet.tilt, type_name=type_name, orbit=planet.orbit, stats=stats
        )
        moon.orbit = orbit
        planet.moons[number - 1] = moon
    return moon


def set_environment(planet, atmosphere, temperature, weather, tectonics):
    planet.atmosphere = atmosphere
    planet.temperature = temperature
    planet.weather = weather
    planet.tectonics = tectonics
    planet.day = get_planet_day(weather, planet.mass)
    planet.lifeforms = get_planet_lifeforms(atmosphere, temperature)


def set_lifeforms(planet, life):
    planet.lifeforms = []
    for name, count in life:
        lifeform_type = lifeform_type_map[name]
        for _ in range(count):
            planet.lifeforms.append(lifeform_type)


def overwrite_sol(system, post_war):
    system.temperature = 5772.0
    system.radius = 1.0
    system.luminosity = SOLAR_LUMINOSITY_W
    system.mass = 1.0
    earth_radius_km = EARTH_RADIUS_M / 1000.0
    gas_pressure = 1e5

    # Orbits in AU, masses in kg, radii in km, pressures in Pa, day lengths in hours
    planets = [
        ('Metal', 0.38709893, 3.301e23, 2439.7, 5e-10, 440.0, 1, 3, 4222.6, 0.034),
        ('Primordial', 0.72333199, 4.8673e24, 6051.8, 9.2e6, 737.0, 8, 2, 2802.0, 177.36),
        ('Water', 1.00000011, 5.9722e24, 6371.0, 101400.0, 288.0, 2, 2, 24.0, 23.44),
        ('Dust', 1.52366231, 6.4169e23, 3389.5, 636.0, 214.0, 2, 2, 24.6597, 25.19),
        ('Gas Giant', 5.20336301, 1.89813e27, 69911.0, gas_pressure, 165.0, 8, 1, 9.9259, 3.13),
        ('Gas Giant', 9.53707032, 5.6832e26, 58232.0, gas_pressure, 134.0, 8, 1, 10.656, 26.73),
        ('Gas Giant', 19.19126393, 8.6811e25, 25362.0, gas_pressure, 76.0, 8, 1, 17.24, 97.77),
        ('Gas Giant', 30.06896348, 1.02409e26, 24622.0, gas_pressure, 72.0, 8, 1, 16.11, 28.32),
        ('Pellucid', 39.48168677, 1.303e22, 1188.3, 1.3, 44.0, 1, 1, 153.2820, 119.51),
    ]
    system.planets = []
    for i, info in enumerate(planets):
        type_name, orbit, mass_kg, radius_km, pressure, temperature, weather, tectonics, hours, tilt = info
        radius = radius_km / earth_radius_km
        density = (mass_kg / EARTH_MASS_KG) * EARTH_DENSITY_G_CM3 / radius ** 3
        atmosphere = pressure / PA_PER_ATM
        day = hours / 24.0
        stats = density, radius, atmosphere, temperature, weather, tectonics, day, tilt
        planet = get_planet(
            False, i, system.size, system.radius, system.luminosity, system.rotation,
            type_name=type_name, orbit=orbit, moon_count=0, stats=stats
        )
        planet.lifeforms = []
        planet.direction = system.rotation
        system.planets.append(planet)

    planet_years = {3: 365.256, 5: 4332.589, 6: 10755.699, 8: 60189.018}
    moons = [
        (3, 'Selenic', 384400.0, 7.346e22, 1737.4, 3e-10, 253.15, 1, 1, 27.3217, 6.68),
        (5, 'Radioactive', 421800.0, 8.932e22, 1821.5, 3.3e-5, 110.0, 1, 4, 1.769138, 0.0),
        (5, 'Halide', 671100.0, 4.8e22, 1560.8, 1e-7, 102.0, 1, 2, 3.551181, 0.1),
        (5, 'Cyanic', 1070400.0, 1.4819e23, 2631.2, 1e-6, 110.0, 1, 1, 7.154553, 0.0),
        (5, 'Pellucid', 1882700.0, 1.0759e23, 2410.3, 7.5e-7, 134.0, 1, 2, 16.689017, 0.0),
        (6, 'Alkali', 1221870.0, 1.3455e23, 2574.73, 146700.0, 93.65, 3, 2, 15.945421, 0.3),
        (8, 'Vinylogous', 354760.0, 2.14e22, 1353.4, 1.4, 38.0, 2, 1, -5.876854, 0.0),
    ]
    for info in moons:
        number, type_name, orbit_km, mass_kg, radius_km, pressure, temperature, weather, tectonics, rotation, tilt = info
        radius = radius_km / earth_radius_km
        density = (mass_kg / EARTH_MASS_KG) * EARTH_DENSITY_G_CM3 / radius ** 3
        atmosphere = pressure / PA_PER_ATM
        day = abs(1.0 / (1.0 / rotation - 1.0 / planet_years[number]))
        stats = density, radius, atmosphere, temperature, weather, tectonics, day, tilt
        planet = system.planets[number - 1]
        moon = overwrite_moon(system, number, len(planet.moons) + 1, type_name, stats)
        moon.orbit = orbit_km / earth_radius_km
        moon.direction = -system.rotation if rotation < 0.0 else system.rotation
        moon.lifeforms = []

    earth = system.planets[2]
    earth.inhabitants = ['Earthling']
    earth.shielded = post_war
    earth.starbase = post_war
    moon = earth.moons[0]
    moon.sites = ['Hierarchy Moon Base'] if post_war else ['Earthling Moon Base']
    if post_war:
        set_lifeforms(moon, [('Brainbox Bulldozers', 10)])
        system.planets[8].encounters = ['Fwiffo']
        system.encounters = ['Earthguard']


planet_overwrite_map = {
    'Eta Vulpeculae': (2, 'Telluric', 2.04, None),
    'Arcturus': (1, 'Redux', 0.39, 1),
    'Procyon': (2, 'Sapphire', None, 0),
    'Vela': (1, 'Water', 1.15, None),
    'Zeta Persei': (1, 'Dust', 0.5, 0),
    'Alpha Tauri': (1, 'Primordial', 2.04, None),
    'Beta Brahe': (1, 'Shattered', 0.8, None),
    'Gamma Brahe': (1, 'Shattered', 0.8, None),
    'Beta Copernicus': (1, 'Shattered', 0.8, None),
    'Gamma Scorpii': (1, 'Shattered', 0.8, None),
    'Epsilon Scorpii': (1, 'Shattered', 0.8, None),
    'Gamma Vulpeculae': (1, 'Water', 1.56, 0),
    'Beta Orionis': (1, 'Telluric', 2.04, None),
    'Gamma Krueger': (1, 'Water', 1.04, 1),
    'Beta Corvi': (4, 'Gas Giant', None, 1),
    'Epsilon Gruis': (1, 'Water', 11.5, 1),
    'Beta Librae': (1, 'Water', 1.52, 2),
    'Betelgeuse': (1, 'Water', None, 0),
    'Zeta Draconis': (1, 'Primordial', 0.65, None),
    'Delta Draconis': (1, 'Water', 0.98, 0),
    'Organon': (1, 'Telluric', 2.03, 1),
    'Beta Aquarii': (1, 'Water', 1.74, 1),
    'Alpha Cerenkov': (1, 'Redux', 2.12, None),
    'Beta Luyten': (1, 'Redux', 0.42, 1),
    'Delta Lyncis': (1, 'Water', 1.10, 0),
    'Gamma Serpentis': (1, 'Water', 1.06, 1),
    'Alpha Tucanae': (1, 'Redux', 1.38, 1),
}

rainbow_systems = [
    'Alpha Andromedae',
    'Gamma Aquarii',
    'Epsilon Draconis',
    'Groombridge',
    'Gamma Kepler',
    'Beta Leporis',
    'Epsilon Lipi',
    'Beta Pegasi',
    'Gamma Reticuli',
    'Zeta Sextanis',
]

melnorme_systems = [
    'Alpha Apodis',
    'Alpha Aquilae',
    'Beta Arae',
    'Alpha Centauri',
    'Alpha Eridani',
    'Alpha Illuminati',
    'Alpha Octantis',
    'Alpha Vulpeculae',
    'Zeeman',
]

homeworld_map = {
    'Beta Aquarii': 'Utwig',
    'Delta Draconis': 'Thraddash',
    'Gamma Krueger': 'Pkunk',
    'Beta Librae': 'Supox',
    'Beta Luyten': 'VUX',
    'Beta Orionis': 'Umgah',
    'Zeta Persei': 'Druuge',
    'Epsilon Scorpii': 'Mycon',
    'Gamma Serpentis': 'Yehat',
    'Alpha Tauri': 'Ilwrath',
    'Alpha Tucanae': 'Zoq-Fot-Pik',
}

artifact_map = {
    'Beta Brahe': 'Sun Device',
    'Gamma Brahe': 'Mycon Egg Case',
    'Beta Copernicus': 'Mycon Egg Case',
    'Zeta Draconis': 'Aqua Helix',
    'Gamma Krueger': 'Clear Spindle',
    'Zeta Persei': 'Rosy Sphere',
    'Gamma Scorpii': 'Mycon Egg Case',
}


def overwrite_systems(systems, post_war):
    state = random.getstate()
    for system in systems:
        name = system.name
        seed_x = round(float(system.x) * 10)
        seed_y = round(float(system.y) * 10)
        random.seed(65536 * seed_y + seed_x)

        if name == 'Sol':
            overwrite_sol(system, post_war)
            continue

        if name in planet_overwrite_map:
            number, type_name, orbit, moon_count = planet_overwrite_map[name]
            planet = overwrite_planet(system, number, type_name, orbit, moon_count)
            if planet.type_name == 'Shattered':
                planet.moons = planet.moons[:2]

        if name in rainbow_systems:
            overwrite_planet(system, 1, 'Rainbow', 0.5, 0)

        if name in homeworld_map:
            system.planets[0].inhabitants = [homeworld_map[name]]

        if name in artifact_map:
            system.planets[0].artifacts = [artifact_map[name]]

        if name == 'Delta Gorno':
            if post_war:
                system.planets = []
                for number in range(1, 7):
                    overwrite_planet(system, number, 'Selenic' if number <= 3 else 'Metal', moon_count=0)
                system.encounters = ['Tanaka']
            else:
                planet = overwrite_planet(system, 1, 'Water')
                set_environment(planet, 1.0, 295.15, 2, 2)
                planet.inhabitants = ['Shofixti']
        elif name == 'Epsilon Gruis':
            system.planets = system.planets[:1]
            planet = system.planets[0]
            planet.mass *= (1.2 / planet.radius) ** 3
            planet.radius = 1.2
            planet.gravity = planet.mass / planet.radius ** 2
            planet.fuel_use = get_planet_fuel_use(planet.type_name, planet.radius, planet.mass)
            set_environment(planet, planet.atmosphere, 304.15, 1, 1)
            set_lifeforms(planet, [('Evil One', 32)])
            moon = overwrite_moon(system, 1, 1, 'Pellucid')
            set_environment(moon, moon.atmosphere, 301.15, 1, 1)
            moon.lifeforms = []
            moon.inhabitants = ['Spathi']
        elif name == 'Vela':
            planet = system.planets[0]
            set_environment(planet, 0.98, 301.15, 1, 1)
            planet.sites = ['Precursor Factory']
            planet.inhabitants = ['Earthling'] if post_war else []
            planet.shielded = post_war
        elif name == 'Betelgeuse':
            planet = system.planets[0]
            set_environment(planet, 0.9, 292.15, 1, 1)
            planet.inhabitants = ['Syreen'] if post_war else []
            planet.shielded = post_war
            planet.starbase = post_war
        elif name == 'Procyon':
            planet = system.planets[1]
            planet.inhabitants = ['Chenjesu', 'Mmrnmhrm'] if post_war else ['Chenjesu']
            planet.shielded = post_war
            planet.starbase = post_war
        elif name == 'Eta Vulpeculae':
            planet = system.planets[1]
            set_environment(planet, 1.44, 301.15, 2, 2)
            planet.inhabitants = [] if post_war else ['Androsynth']
            planet.sites = ['Androsynth Ruins'] if post_war else []
        elif name == 'Arcturus':
            planet = system.planets[0]
            set_environment(planet, planet.atmosphere, planet.temperature, 1, 1)
            planet.inhabitants = [] if post_war else ['Burvixese']
            planet.sites = ['Burvixese Ruins'] if post_war else []
            moon = overwrite_moon(system, 1, 1, 'Selenic')
            moon.artifacts = ['Burvixese HyperWave Caster'] if post_war else []
        elif name == 'Gamma Vulpeculae':
            system.planets[0].inhabitants = ['Orz'] if post_war else []
        elif name == 'Beta Corvi':
            system.planets[3].inhabitants = ['Slylandro']
            system.encounters = ['Slylandro Probes'] if post_war else []
        elif name == 'Alpha Tauri':
            planet = system.planets[0]
            set_environment(planet, planet.atmosphere, planet.temperature, 3, 4)
        elif name == 'Beta Orionis':
            planet = system.planets[0]
            set_environment(planet, planet.atmosphere, planet.temperature, 1, planet.tectonics)
        elif name == 'Beta Aquarii':
            planet = system.planets[0]
            set_environment(planet, planet.atmosphere, planet.temperature, 2, 2)
        elif name == 'Epsilon Camelopardalis':
            moon = overwrite_moon(system, 1, 1)
            moon.sites = ['Syreen Vault'] if post_war else []
            moon.encounters = ['Impounded Syreen Fleet'] if post_war else []
        elif name == 'Alpha Pavonis':
            planet = overwrite_planet(system, 7)
            if planet.type_name == 'Gas Giant':
                planet = overwrite_planet(system, 7, get_moon_type().name)
            planet.sites = ['Ur-Quan Dreadnought Wreck'] if post_war else []
            planet.artifacts = ['Warp Pod'] if post_war else []
        elif name == 'Delta Crateris':
            planet = overwrite_planet(system, 5)
            if post_war:
                planet.moons = []
                planet.encounters = ['Sa-Matra', 'Ur-Quan Guard', 'Kohr-Ah Guard']
        elif name == 'Alpha Cerenkov':
            planet = system.planets[0]
            set_environment(planet, planet.atmosphere, planet.temperature, 3, 1)
            if post_war:
                planet.inhabitants = ['VUX']
                planet.sites = ['ZEX Menagerie']
                planet.encounters = ['Admiral ZEX']
                planet.artifacts = ['Shofixti Maidens']
                set_lifeforms(planet, [('Carousel Beast', 4), ('Amorphous Trandicula', 4), ('Penguin Cyclops', 4)])
        elif name == 'Delta Lyncis':
            planet = system.planets[0]
            set_environment(planet, planet.atmosphere, planet.temperature, 3, 1)
            set_lifeforms(planet, [('ZEX\'s Beauty', 1), ('Whackin\' Bush', 5), ('Glowing Medusa', 5)])
        elif name == 'Organon':
            set_environment(system.planets[0], 2.0, 308.15, 4, 2)
        elif name == 'Zeta Hyades':
            moon = overwrite_moon(system, 6, 2)
            moon.artifacts = ['Utwig Bomb']
        elif name == 'Delta Vulpeculae':
            moon = overwrite_moon(system, 2, 3, 'Treasure')
            moon.artifacts = ['Taalo Shield']

        if post_war:
            if name in melnorme_systems:
                system.encounters = ['Melnorme Trader']
            elif name == 'Rigel':
                system.encounters = ['Zoq-Fot-Pik Scout']
            elif name == 'Beta Orionis':
                system.planets[0].encounters = ['Talking Pet']
            elif name == 'Beta Librae':
                system.planets[0].artifacts = ['Broken Ultron']

    random.setstate(state)


def main(post_war):
    # Mineral types
    with open('raw_minerals.txt') as r, open('minerals.txt', 'w') as w:
        lines = r.readlines()
        for line in lines:
            line = line.rstrip()
            if line:
                parts = line.split('\t')
                name = parts[0]
                category = parts[1].split('.png ')[1]
                value = mineral_value_map[category]
                density = int(parts[3])
                mineral_types[name] = MineralType(name, category, value, density)
                w.write(f'{name}&&{category}&&{value}&&{density}\n')

    # Lifeform types
    with open('raw_lifeforms.txt') as r, open('lifeforms.txt', 'w') as w:
        lines = r.readlines()
        for line in lines:
            line = line.rstrip()
            if line:
                parts = line.split('\t')
                name = parts[0]
                behaviour = lifeform_behaviour_map[parts[2]]
                intelligence = lifeform_intelligence_map[parts[3]]
                value = int(parts[4])
                health = int(parts[5])
                speed = lifeform_speed_map[parts[6]]
                danger = lifeform_danger_map[parts[7]]
                lifeform_type = LifeformType(name, behaviour, intelligence, value, health, speed, danger)
                lifeform_types.append(lifeform_type)
                lifeform_type_map[name] = lifeform_type
                w.write(f'{name}&&{behaviour}&&{intelligence}&&{value}&&{health}&&{speed}&&{danger}\n')

    # Planet types
    with open('raw_planets.txt') as r, open('planets.txt', 'w') as w:
        lines = r.readlines()
        for line in lines:
            line = line.rstrip()
            if line:
                parts = line.split('\t')
                name = parts[0]
                size, surface = parts[1].split(', ')
                size, surface = planet_size_map[size], planet_surface_map[surface]
                color_name = parts[2]
                color = planet_color_map[color_name]
                tectonics = planet_tectonics_map[parts[3]]
                density, weather = parts[4].split(', ')
                density, weather = planet_density_map[density], planet_weather_map[weather]
                minerals = parse_planet_minerals(parts[5])
                planet_type = PlanetType(name, size, surface, color, tectonics, density, weather, minerals)
                planet_types.append(planet_type)
                planet_type_map[name] = planet_type
                mineral_info = []
                for mineral_type, quantity, quality in minerals:
                    mineral_info.append(f'{mineral_type.name},{quantity[0]},{quantity[1]},{quality[0]},{quality[1]}')
                mineral_info = ';;'.join(mineral_info)
                w.write(f'{name}&&{size}&&{surface}&&{color_name}&&'
                        f'{tectonics[0]},{tectonics[1]}&&{density[0]},{density[1]}&&'
                        f'{weather[0]},{weather[1]}&&{mineral_info}\n')

    # Systems
    systems = []
    with open('raw_stars.txt') as r:
        lines = r.readlines()
        for line in lines:
            line = line.rstrip()
            if line:
                parts = line.split('\t')
                color, size = parts[2], parts[3]
                if color and size:
                    coords = parts[4].split(' : ')
                    if len(coords) == 2:
                        # Star
                        star_name = (parts[1] + ' ' + parts[0]).lstrip()
                        star_x, star_y = coords
                        star_color = get_star_color(color)
                        star_temperature = random.uniform(*star_temperature_map[star_color])
                        star_size = star_size_map[size]
                        star_radius = random.uniform(*star_radius_map[star_size])
                        star_luminosity = get_star_luminosity(star_temperature, star_radius)
                        star_mass = get_star_mass(star_luminosity)
                        system_rotation = 1 if random.getrandbits(1) else -1

                        # Planets
                        planets = []
                        planet_probability = system_planet_chance_map[star_size]
                        for i in range(system_planet_max_count_map[star_size]):
                            if random.random() < planet_probability:
                                planets.append(
                                    get_planet(False, i, star_size, star_radius, star_luminosity, system_rotation)
                                )

                        systems.append(
                            SystemData(star_name, star_x, star_y, star_color, star_temperature, star_size,
                                       star_radius, star_luminosity, star_mass, system_rotation, planets, [])
                        )

    overwrite_systems(systems, post_war)
    with open('systems.txt', 'w') as w:
        for system in systems:
            for i, planet in enumerate(system.planets):
                planet.number = i + 1
                for j, moon in enumerate(planet.moons):
                    moon.number = j + 1
            planets = '||'.join([planet_str(p, False) for p in system.planets])
            encounters = ';;'.join(system.encounters)
            w.write(f'{system.name}&&{system.x}&&{system.y}&&'
                    f'{system.color}&&{system.temperature}&&{system.size}&&{system.radius}&&{system.luminosity}&&'
                    f'{system.mass}&&{planets}&&{encounters}\n')

    # Races
    raw_races = 'raw_races_post_war.txt' if post_war else 'raw_races.txt'
    with open(raw_races) as r, open('races.txt', 'w') as w:
        lines = r.readlines()
        for line in lines:
            line = line.rstrip()
            if line:
                name, side, ship, x, y, radius = line.split('\t')
                w.write(f'{name}&&{side}&&{ship}&&{x}&&{y}&&{radius}\n')

    # Ships
    with open('raw_ships.txt') as r, open('ships.txt', 'w') as w:
        lines = r.readlines()
        for line in lines:
            line = line.rstrip()
            if line:
                parts = line.split(';;')
                name = parts[0]
                crew = '??'.join(parts[1].split(','))
                battery = float(parts[2])
                battery_regen = 24.0 * float(parts[3]) / (1.0 + float(parts[4]))
                mass = 28080.0 * float(parts[5])
                max_vel = 24.0 * float(parts[6])
                max_ang_vel = 9.425 / (1.0 + float(parts[7]))

                im = Image.open(f'raw_ships/{name}-big-000.png')
                pix: typing.Any = im.load()

                width, height = im.size
                cx, cy = width / 2, height / 2

                area, moi = 0.0, 0.0
                for x in range(width):
                    for y in range(height):
                        da = 0.0100392157 * pix[x, y][3]
                        area += da
                        dx, dy = 0.5 + x - cx, 0.5 + y - cy
                        moi += da * (dx * dx + dy * dy + 0.16666666666666666)

                density = mass / area
                moi *= density

                sqrt_area = math.sqrt(area)
                thrust = 0.0 * sqrt_area * max_vel + 0.1 * area * max_vel * max_vel
                area_3_2 = area * sqrt_area
                ang_thrust = 0.0 * area_3_2 * max_ang_vel + 0.04 * area * area_3_2 * max_ang_vel * max_ang_vel

                w.write(f'{name.title()}&&{crew}&&{mass}&&{moi}&&{area}&&{thrust}&&{ang_thrust}&&'
                        f'{battery}&&{battery_regen}\n')


if __name__ == '__main__':
    main(False)
