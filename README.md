# hsl3-weatherdata-ecowitt

A logic node for the GIRA HomeServer for ecowitt weather data processing. This receives and processes Ecowitt formatted weather data, making it accessible within the Gira automation ecosystem. The data is received by the HomeServer through a IP/KNX telegrams (receive) arrangement.
In this repository is a Python framework for building HSL3 (HomeServer Logic 3) modules for Gira HomeServer / Facility Server included. This is developed via [GiraHS HSL3 Development Framework](https://github.com/martinwelgraven/girahs-hsl3)

## Features

- **Weather Data Integration**: Parse Ecowitt weather station data
- **Unit Conversion**: Support for multiple unit systems (Celsius/Fahrenheit, km/h/mph, bar/hPa, mm/inch)

## Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Usage](#usage)
- [HSL3 Concepts](#hsl3-concepts)
- [Data Formats](#data-formats)
- [License](#license)

## Installation

### Requirements

- Python 3.9.6
- Development dependencies: PyYAML and python-dotenv

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd hsl3-weatherdata-ecowitt
```

## Project Structure

```
hsl3/                              # Core HSL3 framework
│
src/hsl3_personal_weatherstation_data/  # Generated logic modules
  ├── config_personal_weatherstation_data.yaml        # Weather data configuration
  ├── hsl3_14649_personal_weatherstation_data.py      # Generated logic module
  ├── 14649_personal_weatherstation_data.hsl          # HSL3 source (if applicable)
  └── log14649.html                          # Html information file
  └── style.css                              # Styles for HTML information file
│
tests/                             # Test suite
└── test_14649_personal_weatherstation_data.py     # Example test and server demo
```

### Ecowitt Weather Station Format

The server accepts HTTP POST requests with URL-encoded weather data from Ecowitt weather stations:

```
POST /ecowittData HTTP/1.1
Content-Type: application/x-www-form-urlencoded

PASSKEY=000000AC0C0C0F000000000000A00000
&stationtype=EasyWeatherV1.7.5
&dateutc=2026-03-05+09:56:55
&tempinf=67.3
&humidityin=47
&baromrelin=30.245
&baromabsin=30.154
&tempf=51.8
&humidity=76
&winddir=147
&windspeedmph=0.4
&windgustmph=1.1
&maxdailygust=6.9
&rainratein=0.000
&eventrainin=0.000
&hourlyrainin=0.000
&dailyrainin=0.023
&weeklyrainin=0.000
&monthlyrainin=0.000
&yearlyrainin=135.969
&totalrainin=135.969
&solarradiation=48.63
&uv=0
&vpd=0.093
&wh65batt=0
&freq=868M
&model=WS2900_V2.01.18
```

#### Key Fields

| Field | Type | Description |
|-------|------|-------------|
| `PASSKEY` | string | Authentication key |
| `stationtype` | string | Weather station model |
| `dateutc` | string | UTC timestamp |
| `tempf` / `tempinf` | float | Temperature (Fahrenheit) |
| `humidity` / `humidityin` | int | Humidity percentage (0-100) |
| `windspeedmph` | float | Wind speed (mph) |
| `windgustmph` | float | Wind gust (mph) |
| `winddir` | int | Wind direction (0-360°) |
| `baromrelin` | float | Relative barometric pressure |
| `baromabsin` | float | Absolute barometric pressure |
| `rainratein` | float | Current rain rate |
| `eventrainin` | float | Rainfall for the current rain event |
| `hourlyrainin` | float | Rainfall for the current hour |
| `dailyrainin` | float | Daily rainfall |
| `weeklyrainin` | float | Weekly rainfall |
| `monthlyrainin` | float | Monthly rainfall |
| `yearlyrainin` | float | Yearly rainfall |
| `totalrainin` | float | Total accumulated rainfall |
| `solarradiation` | float | Solar radiation intensity |
| `uv` | int | UV index |
| `vpd` | float | Vapor Pressure Deficit |
| `wh65batt` | int/string | Outdoor sensor battery status |
| `freq` | string | Radio frequency or band |
| `model` | string | Weather station model |

### Unit Conversion

Configure unit preferences via configuration inputs. The module supports:

- **Temperature**: Celsius (1) or Fahrenheit (0)
- **Wind Speed**: km/h (1) or mph (0)
- **Pressure**: bar (1) or hPa (0)
- **Rainfall**: mm (1) or inch (0)
- **Vapor Pressure**: mbar (2), hPa (1), or kPa (0)

## Testing

### Running Tests

```bash
python tests/test_14649_personal_weatherstation_data.py
```

### Test Configuration

Inside the test file, you can enable/disable the HTTP server:

```python
use_server = False  # Set to True to start HTTP server during tests
```

## License

This project is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0). See the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please ensure:

- Code follows the existing structure and naming conventions
- JSON configurations are properly formatted and validated
- Tests pass before submitting pull requests
- New features include corresponding documentation

## Additional Resources

- [Gira HomeServer Documentation](https://www.gira.de/) (official Gira resources)
- [Ecowitt Weather Station Documentation](https://www.ecowitt.net/)
- Python standard library: `http.server`, `json`, `threading`, `urllib.parse`

## Support

For issues or questions:

1. Check existing issues on the repository
2. Review configuration examples in `src/`
3. Run tests to isolate problems
4. Enable debug output using HSL3 debug sections