<div align="center">

# HA WeatherSense - Feels-Like Temperature, Comfort Levels & Dynamic Icons

</div>
<div align="center">

![GitHub release](https://img.shields.io/github/v/release/smkrv/ha-weathersense?style=flat-square) ![GitHub last commit](https://img.shields.io/github/last-commit/smkrv/ha-weathersense?style=flat-square) [![License: PolyForm Noncommercial](https://img.shields.io/badge/License-PolyForm%20NC%201.0-lightgrey.svg?style=flat-square)](https://polyformproject.org/licenses/noncommercial/1.0.0) [![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration) ![English](https://img.shields.io/badge/lang-EN-blue?style=flat-square) ![Russian](https://img.shields.io/badge/lang-RU-red?style=flat-square) ![German](https://img.shields.io/badge/lang-DE-black?style=flat-square) ![Spanish](https://img.shields.io/badge/lang-ES-yellow?style=flat-square) ![Hindi](https://img.shields.io/badge/lang-HI-orange?style=flat-square) ![Chinese](https://img.shields.io/badge/lang-ZH--Hans-green?style=flat-square) ![Czech](https://img.shields.io/badge/lang-CS-11457E?style=flat-square)

</div>

<div align="center">

  <img src="https://raw.githubusercontent.com/smkrv/ha-weathersense/main/assets/images/ha-weathersense-screenshot.png" alt="HA WeatherSense feels-like temperature sensor" style="width: 50%; max-width: 512px; max-height: 408px; object-fit: contain;"/>
</div>
<div align="center">

  <img src="https://raw.githubusercontent.com/smkrv/ha-weathersense/main/custom_components/weathersense/icons/icon%402x.png" alt="Logo: HA WeatherSense" style="width: 10%; max-width: 32px; max-height: 32px; aspect-ratio: 1/1; object-fit: contain;"/>

  Perceived temperature, thermal comfort classification, and an `is_comfortable` state flag calculated locally in Home Assistant from your existing sensors.

</div>

## Features

- Outdoor and indoor feels-like temperature calculation with zero cloud calls (`iot_class: calculated`)
- Uses temperature, humidity, wind speed, atmospheric pressure, solar radiation, and wind direction (with separate indoor and outdoor comfort texts)
- Stable English `comfort_level` and `calculation_method_key` attributes for automations, paired with localized display attributes in 7 languages (EN, RU, DE, ES, HI, ZH-Hans, CS)
- Dynamic MDI icons mapped to the current comfort level
- Optional EMA output smoothing with comfort attributes recalculated from the published smoothed value
- Output display unit override (°C or °F) plus automatic input unit conversion:
  - Temperature: °C, °F, K
  - Wind speed: m/s, km/h, mph, kn, ft/s, Beaufort
  - Pressure: kPa, hPa, mbar, mmHg, inHg, Pa, bar, cbar, psi
  - Solar radiation: W/m², BTU/(h·ft²)

## Companion Card

[**WeatherSense Card**](https://github.com/smkrv/ha-weathersense-card) is a custom Lovelace card built for this integration (requires WeatherSense >= 1.3.0).

<p align="center">
  <a href="https://github.com/smkrv/ha-weathersense-card"><img src="https://raw.githubusercontent.com/smkrv/ha-weathersense-card/main/screenshots/screenshot.webp" alt="WeatherSense Card" style="max-width: 500px;" width="500" /></a>
</p>

- Normal, compact, and ultra-compact layouts with comfort-colored themes
- Extended metrics (temperature, humidity, wind speed, pressure) with per-metric unit overrides
- Multi-language UI (EN, RU, DE, ES, HI, ZH-CN, CS) and light/dark theme support
- [Install via HACS](https://github.com/smkrv/ha-weathersense-card)

## Installation

### HACS (Recommended)

<a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=smkrv&repository=ha-weathersense&category=Integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" width="170" height="auto"></a>

1. Make sure [HACS](https://hacs.xyz/) is installed in your Home Assistant instance.
2. Add `https://github.com/smkrv/ha-weathersense` as a custom repository under `HACS > Integrations > Menu > Custom repositories` (category: Integration).
3. Install **HA WeatherSense** and restart Home Assistant.

### Manual Installation

1. Download the latest release zip from [GitHub Releases](https://github.com/smkrv/ha-weathersense/releases) and extract `weathersense` into your Home Assistant `custom_components/` directory.
2. Restart Home Assistant.

## Configuration

1. Open `Settings > Devices & Services > Add Integration` and search for **HA WeatherSense**.
2. Enter the sensor name (fixed after initial setup) and select the required **Temperature** and **Humidity** sensors.
3. Optionally pick **Wind Speed**, **Pressure**, **Solar Radiation**, and **Wind Direction** sensors.
4. Choose **Outdoor/Indoor** mode, optional wind direction correction (experimental), EMA smoothing, and a **Display Temperature Unit**.

Source sensors, mode, smoothing, and display unit can be changed later in the integration's **Configure** dialog; optional sensors and the display unit can also be cleared there. The display unit is applied as a per-entity unit override (the same setting shown in the entity UI); when cleared, the entity follows your Home Assistant unit system. Add multiple entries for separate rooms or outdoor zones.

## Sensor Attributes

| Attribute | Description |
|-----------|-------------|
| `comfort_level` | Stable comfort key (e.g. `slightly_cool`) for automations and the companion card |
| `comfort_level_localized` | Comfort level name in your Home Assistant language |
| `comfort_description` | Short comfort summary tailored to outdoor or indoor mode, localized |
| `comfort_explanation` | Detailed comfort guidance tailored to outdoor or indoor mode, localized |
| `calculation_method` | Localized calculation method name |
| `calculation_method_key` | Stable method key: `heat_index`, `wind_chill`, `steadman`, or `indoor` |
| `temperature` | Source temperature converted to °C (`temperature_unit`: `°C`) |
| `humidity` | Source relative humidity clamped to 0-100% (`humidity_unit`: `%`) |
| `wind_speed` | Source wind speed in m/s if available (`wind_speed_unit`: `m/s`) |
| `pressure` | Source pressure in kPa if available (`pressure_unit`: `kPa`) |
| `wind_direction` | Source wind direction in degrees if available (`wind_direction_unit`: `°`) |
| `wind_direction_correction_applied` | Wind direction adjustment in °C when enabled and non-zero |
| `is_outdoor` | Boolean indicating outdoor (`true`) or indoor (`false`) mode |
| `time_of_day` | Local timestamp (`YYYY-MM-DD HH:MM:SS`) of the last calculation |
| `is_comfortable` | Boolean comfort flag (`comfortable`, `slightly_cool`, `slightly_warm` outdoors; `comfortable`, `slightly_warm` indoors) |

> **Availability & logging:** `comfort_level` and `calculation_method_key` always stay in English, while display text attributes follow your Home Assistant language. The sensor becomes `unavailable` when required inputs are missing, offline, non-numeric, outside `-80..80 °C`, or reference the WeatherSense entity itself. Humidity outside `0-100%` is clamped. Required outages, invalid readings (including bad optional values), and unsupported units log once per episode as a warning naming the source entity, and re-warn only after clearing and recurring. Offline (`unavailable`/`unknown`) optional sensors drop their attribute and fall back silently (calm wind, no pressure/direction/solar adjustment).

## Dynamic Icons

| Comfort Level | Icon |
|---------------|------|
| `extreme_cold` | `mdi:snowflake-alert` |
| `very_cold` | `mdi:snowflake-thermometer` |
| `cold` | `mdi:thermometer-low` |
| `cool` | `mdi:thermometer-minus` |
| `slightly_cool` | `mdi:thermometer-minus` |
| `comfortable` | `mdi:hand-okay` |
| `slightly_warm` | `mdi:thermometer-plus` |
| `warm` | `mdi:thermometer-high` |
| `hot` | `mdi:thermometer-alert` |
| `very_hot` | `mdi:heat-wave` |
| `extreme_hot` | `mdi:fire-alert` |

## Calculation Pipeline

### Outdoor Mode

| Condition | Model | Notes |
|-----------|-------|-------|
| `T >= 27 °C` and `RH >= 40%` | Heat Index | Rothfusz regression with NWS/WPC simple-average gate; ignores wind |
| `T <= 10 °C` and `wind > 1.34 m/s` | Wind Chill | JAG/TI formula (min effective wind 4.828 km/h); ignores humidity |
| All other conditions | Steadman Apparent Temp | Universal humidity and wind apparent temperature |

After choosing the base model, outdoor mode applies diurnal solar gain or nighttime `-0.5 °C` cooling (scaled by solar radiation when configured), barometric pressure adjustment if available, and optional cosine wind-direction adjustment when enabled.

### Indoor Mode

Indoor mode uses only temperature and humidity: dry air (`< 30%`) cools by `0.05 °C` per percentage point below 30%, and humid air (`> 60%`) warms by `0.05 °C` per percentage point above 60%. Solar, wind, and pressure inputs are ignored indoors.

## Outdoor and Indoor Comfort Scales

Outdoor comfort levels reflect cold-exposure and heat-stress thresholds, while indoor mode uses separate room-comfort descriptions and explanations without frostbite or heat-stroke warnings.

### Outdoor Comfort Levels

| Level | Description | Explanation |
|-------|-------------|-------------|
| `extreme_cold` | Extreme Cold Stress | Extreme risk: frostbite possible in less than 5 minutes |
| `very_cold` | Very Strong Cold Stress | High risk: frostbite possible in 5-10 minutes |
| `cold` | Strong Cold Stress | Warning: frostbite possible in 10-30 minutes |
| `cool` | Moderate Cold Stress | Caution: prolonged exposure may cause discomfort |
| `slightly_cool` | Slight Cold Stress | Slightly cool: light discomfort for sensitive individuals |
| `comfortable` | No Thermal Stress (Comfort) | Optimal thermal conditions: most people feel comfortable |
| `slightly_warm` | Slight Heat Stress | Slightly warm: light discomfort for sensitive individuals |
| `warm` | Moderate Heat Stress | Caution: fatigue possible with prolonged exposure |
| `hot` | Strong Heat Stress | Extreme caution: heat exhaustion possible |
| `very_hot` | Very Strong Heat Stress | Danger: heat cramps and exhaustion likely |
| `extreme_hot` | Extreme Heat Stress | Extreme danger: heat stroke imminent |

### Indoor Comfort Levels

| Level | Description | Explanation |
|-------|-------------|-------------|
| `cold` | Cold Indoors | Below indoor comfort range: consider increasing heating or wearing warmer clothing |
| `cool` | Cool Indoors | Below preferred indoor range: may feel chilly while sitting |
| `slightly_cool` | Slightly Cool Indoors | Slightly cool indoors: comfortable for activity or sleep, cool when resting |
| `comfortable` | Comfortable Indoors | Temperature and humidity are within the indoor comfort range |
| `slightly_warm` | Slightly Warm Indoors | Slightly warm indoors: light ventilation may improve comfort |
| `warm` | Warm Indoors | Above indoor comfort range: consider ventilation or cooling |
| `hot` | Hot Indoors | Too warm for indoor comfort: cooling or ventilation recommended |

## Example Automations and Card

### Adjust HVAC based on feels-like temperature

```yaml
automation:
  - alias: "Adjust HVAC based on feels-like temperature"
    trigger:
      - platform: numeric_state
        entity_id: sensor.feels_like_temperature
        above: 26
    action:
      - service: climate.set_temperature
        target:
          entity_id: climate.living_room
        data:
          temperature: 23
```

### Notify when conditions become uncomfortable

```yaml
automation:
  - alias: "Notify when outdoor conditions become uncomfortable"
    trigger:
      - platform: template
        value_template: "{{ state_attr('sensor.outdoor_feels_like', 'is_comfortable') is false }}"
    action:
      - service: notify.mobile_app
        data:
          title: "Weather Alert"
          message: >
            {{ state_attr('sensor.outdoor_feels_like', 'comfort_description') }}.
            Feels like {{ states('sensor.outdoor_feels_like') }}°.
            {{ state_attr('sensor.outdoor_feels_like', 'comfort_explanation') }}
```

### Display comfort description in an Entities card

```yaml
type: entities
entities:
  - entity: sensor.feels_like_temperature
    secondary_info: last-changed
    name: Feels Like Temperature
    icon: mdi:thermometer
    tap_action:
      action: more-info
  - type: attribute
    entity: sensor.feels_like_temperature
    attribute: comfort_description
    name: Comfort
```

## Scientific Background

### Heat Index
The Heat Index uses the Rothfusz regression from NWS Technical Attachment [SR 90-23](https://www.weather.gov/media/ffc/ta_htindx.PDF) with the two-step simple-average gate and low/high-humidity adjustments defined by the [NWS Weather Prediction Center](https://www.wpc.ncep.noaa.gov/html/heatindex_equation.shtml). Values exceeding `70 °C` are capped at `temperature + 25 °C` to bound polynomial extrapolation outside Steadman's empirical table.

### Wind Chill Temperature
Wind Chill uses the 2001/2002 JAG/TI formula adopted by Environment Canada and the US National Weather Service (`WCT = 13.12 + 0.6215*T - 11.37*V^0.16 + 0.3965*T*V^0.16`, minimum wind `4.828 km/h`), calibrated from DCIEM wind tunnel trials (Osczevski & Bluestein, 2005).

### Steadman Apparent Temperature
Moderate outdoor temperatures use Steadman's (1994) Australian Bureau of Meteorology apparent temperature `AT = T + 0.33*e - 0.70*v - 4.00`, with vapor pressure `e` (in hPa) computed from the Tetens equation.

### Solar, Pressure, and Wind Direction Adjustments
- **Solar radiation:** half-sine diurnal curve across a fixed `06:00-18:00` window (Collares-Pereira & Rabl, 1979) up to `+2.5 °C`, attenuated by cloud cover estimated from solar irradiance (`1000 W/m²` clear sky), plus `-0.5 °C` nighttime cooling.
- **Pressure:** linear heuristic `0.1 * (101.3 - pressure)` around standard atmospheric pressure (`101.325 kPa`, 10th CGPM 1954). Custom approximation, not a peer-reviewed formula.
- **Wind direction (experimental, off by default):** hemisphere-aware `±1.0 °C * cos(direction)` adjustment. Custom heuristic, not peer-reviewed.

### Indoor Comfort Model
Indoor comfort bands (`< 16` cold, `< 18` cool, `< 20` slightly cool, `20-24` comfortable depending on `30-70%` RH, `24-26` slightly warm, `26-28` warm, `> 28 °C` hot) are a simplified heuristic inspired by typical comfort ranges in ISO 7730 and ASHRAE Standard 55. It does not compute full PMV/PPD (mean radiant temperature, air velocity, clothing insulation, or metabolic rate).

### References
1. Rothfusz, L.P. (1990). "The Heat Index 'Equation'." NWS Technical Attachment SR/SSD 90-23. [[PDF]](https://www.weather.gov/media/ffc/ta_htindx.PDF)
2. Steadman, R.G. (1994). "Norms of apparent temperature in Australia." *Australian Meteorological Magazine*, 43, 1-16. [[PDF]](http://www.bom.gov.au/jshess/docs/1994/steadman.pdf)
3. Osczevski, R. & Bluestein, M. (2005). "The new wind chill equivalent temperature chart." *Bulletin of the American Meteorological Society*, 86(10), 1453-1458. [DOI: 10.1175/BAMS-86-10-1453](https://doi.org/10.1175/BAMS-86-10-1453)
4. Collares-Pereira, M. & Rabl, A. (1979). "The average distribution of solar radiation - correlations between diffuse and hemispherical and between daily and hourly insolation values." *Solar Energy*, 22, 155-164. [DOI: 10.1016/0038-092X(79)90100-2](https://doi.org/10.1016/0038-092X(79)90100-2)
5. ISO 7730. "Ergonomics of the thermal environment - Analytical determination and interpretation of thermal comfort using calculation of the PMV and PPD indices and local thermal comfort criteria."
6. ASHRAE Standard 55. "Thermal Environmental Conditions for Human Occupancy."
7. NWS Weather Prediction Center. [Heat Index Calculation](https://www.wpc.ncep.noaa.gov/html/heatindex_equation.shtml), [Wind Chill Chart](https://www.weather.gov/safety/cold-wind-chill-chart).
8. Australian Bureau of Meteorology. [Thermal Comfort observations](https://www.bom.gov.au/info/thermal_stress/).

## Roadmap

- Optional PMV/PPD indoor comfort mode (clothing and activity parameters)
- Sunrise/sunset-aware solar window using Home Assistant `sun.sun`
- Custom comfort thresholds configuration
- UV index input support

## Troubleshooting

### Common Issues

1. **Unrealistic temperature values**: Check source sensor units and verify readings are finite and in range (`-80..80 °C`).
2. **Unexpected comfort wording**: Confirm the entry's outdoor/indoor mode matches the sensor location.
3. **Sensor shows `unavailable`**: Check Home Assistant logs; warnings name both the WeatherSense sensor and the failing source entity, e.g. `sensor.feels_like: temperature source sensor.outdoor_temp is unavailable`.

### Debug Logging

Add this to `configuration.yaml`, restart Home Assistant, and inspect the logs for unit conversions and per-step calculation values:

```yaml
logger:
  default: info
  logs:
    custom_components.weathersense: debug
```

## Warranty and License

Calculated comfort readings and labels are provided for informational purposes only and are not medical or safety advice.

Author: SMKRV. Licensed under [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0) - see [LICENSE](LICENSE) for full warranty disclaimers and liability limits.

---

## Support

You can support this project by reporting issues, suggesting improvements, or starring the repository.

**USDT Wallet (TRC10/TRC20):** `TXC9zYHYPfWUGi4Sv4R1ctTBGScXXQk5HZ`

---

<div align="center">

[Report Bug](https://github.com/smkrv/ha-weathersense/issues) | [Request Feature](https://github.com/smkrv/ha-weathersense/issues)

</div>
