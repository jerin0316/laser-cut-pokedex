
# Laser-Cut Pokédex

A custom Pokédex-inspired device designed in AutoCAD and fabricated using laser-cut wooden components. The enclosure houses a Raspberry Pi LCD display and recreates the recognizable form factor of the Pokédex from the Pokémon franchise.

## Project Overview

This project explores CAD design, digital fabrication, and electronics integration through the construction of a physical Pokédex-inspired enclosure.

## Design Features

- **Custom CAD Design:** Enclosure designed in AutoCAD with geometry prepared for laser cutting.
- **Wooden Construction:** Laser-cut wooden panels assembled to form the device housing.
- **LCD Integration:** Raspberry Pi LCD fitted into the front of the enclosure.
- **Rear Indicator Opening:** Small opening allows the LCD's indicator light to remain visible from the back.
- **Accessible Wiring:** Exposed wiring connections provide visibility and access to electronic components.

## Tools & Technologies

- AutoCAD
- Laser Cutting
- Wood Fabrication
- Raspberry Pi Pico
- 16x2 LCD Display
- MicroPython

## Software & Electronics

The Raspberry Pi Pico controls the LCD display using MicroPython and an I2C connection.

The current program features:
- Character-by-character text animation.
- Two-line LCD text display.
- Blinking cursor functionality.
- Startup message displaying "Choose your Pokemon!"

### Source Code

The LCD display program is available in [`code/pokedex_lcd.py`](code/pokedex_lcd.py).

## Fabrication Process

The enclosure was designed in AutoCAD, with individual wooden components prepared for laser cutting and assembled into the final housing. The LCD was integrated into the front panel, while the rear design accommodates the indicator light and accessible wiring connections.

## Project Gallery

<!-- Add project photographs here -->

![Front View](images/front-view.jpg)

![Rear View](images/rear-view.jpg)

![Side View](images/side-view.jpg)

## Inspiration & Disclaimer

This is an independent, noncommercial, fan-made project inspired by the Pokédex from the Pokémon franchise. Pokémon and related intellectual property belong to their respective owners. This project is not affiliated with or endorsed by Nintendo, Game Freak, Creatures Inc., or The Pokémon Company.
