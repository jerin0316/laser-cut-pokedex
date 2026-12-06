"""
Jerin Lin
Pokédex LCD Enclosure Display
Inspired by Northeastern University FYELIC GitHub
Date: 12/5/26
"""

from machine import I2C, Pin
from pico_i2c_lcd import I2cLcd
from time import sleep

# LCD Setup
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
I2C_ADDR = i2c.scan()[0]
lcd = I2cLcd(i2c, I2C_ADDR, 2, 16)

# Function to display text one character at a time
def slowType(lcd, text, delay=0.1):
    for i in text:
        lcd.putstr(i)
        sleep(delay)

# Main Program
while True:
    lcd.clear()
    # Display startup message
    lcd.show_cursor()
    lcd.blink_cursor_on()
    slowType(lcd, "Choose your", 0.2)
    sleep(0.2)
    lcd.move_to(0, 1)
    slowType(lcd, "Pokemon!", 0.2)
    # Keep message displayed
    sleep(3)
    # Turn off cursor
    lcd.blink_cursor_off()
    lcd.hide_cursor()
    sleep(1)
    lcd.clear()
