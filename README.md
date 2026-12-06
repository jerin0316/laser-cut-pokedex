
# Laser-Cut Pokédex

A custom Pokédex-inspired device designed in AutoCAD and fabricated using laser-cut wooden components. The enclosure houses a Raspberry Pi Pico and 16x2 LCD display, recreating the recognizable form factor of the Pokédex from the Pokémon franchise.

## Project Overview

This project explores CAD design, digital fabrication, and electronics integration through the construction of a physical Pokédex-inspired enclosure.

## Design Features

- **Custom CAD Design:** Enclosure designed in AutoCAD with geometry prepared for laser cutting.
- **Wooden Construction:** Laser-cut wooden panels assembled to form the device housing.
- **LCD Integration:** 16x2 LCD display fitted into the front of the enclosure and controlled by a Raspberry Pi Pico.
- **Rear Indicator Opening:** Small opening allows the LCD's indicator light to remain visible from the back.
- **Accessible Wiring:** Exposed wiring connections provide visibility and access to electronic components.
- **Painted Finish:** Painted exterior to improve the appearance of the enclosure.

## Tools & Technologies

- AutoCAD
- Laser Cutting
- Wood Fabrication
- Raspberry Pi Pico
- 16x2 LCD Display
- MicroPython

## Materials

- Wood
- Paint
- Super Glue
- Electrical Wiring
- LCD Display
- Raspberry Pi Pico

## Software & Electronics

The Raspberry Pi Pico controls the LCD display using MicroPython and an I2C connection.

The current program features:
- Character-by-character text animation.
- Two-line LCD text display.
- Blinking cursor functionality.
- Startup message displaying **"Choose your Pokemon!"**

### Source Code

[**View LCD Python Code**](code/pokedex_lcd.py)

### Wiring Diagram

The following diagram illustrates the electrical connections between the Raspberry Pi Pico and the LCD display.

![Pokédex Wiring Diagram](images/wiring-diagram.png)

The editable Fritzing project is available [here](electronics/pokedex-wiring-diagram.fzz).

### External Libraries & Acknowledgments

This project references MicroPython code and LCD libraries from the Northeastern University First Year Engineering Learning & Innovation Center (FYELIC).

- **Organization:** First Year Engineering Learning & Innovation Center (FYELIC), Northeastern University
- **Repository:** [**FYELIC MicroPython**](https://github.com/fyelic/fyelic-micropython)
- **Referenced libraries:** `pico_i2c_lcd.py` and `lcd_api.py`

The main program, `pokedex_lcd.py`, was developed for this project. Credit for the supporting libraries belongs to their original contributors.

Special thanks to FYELIC at Northeastern University for providing these educational resources.

## Fabrication Process

1. **CAD Design:** Designed the enclosure in AutoCAD, preparing the geometry for laser cutting.
2. **Laser Cutting:** Fabricated the individual wooden enclosure components.
3. **Assembly:** Joined the wooden components using super glue.
4. **Finishing:** Applied paint to the wooden enclosure.
5. **Electronics Integration:** Installed the LCD display and Raspberry Pi Pico, with accessible wiring connections and a rear indicator opening.

## Project Gallery

### Finished Product

![Hero View](images/hero.jpeg)

### Design & Construction

![Front View](images/front-view.jpeg)

![Rear View](images/rear-view.jpeg)

![Side View](images/side-view.jpeg)

### Electronics & Assembly

![Assembly](images/assembly.jpeg)

## Inspiration & Disclaimer

This is an independent, noncommercial, fan-made project inspired by the Pokédex from the Pokémon franchise. Pokémon and related intellectual property belong to their respective owners. This project is not affiliated with or endorsed by Nintendo, Game Freak, Creatures Inc., or The Pokémon Company.
