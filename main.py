serial.redirect(pins.D2, pins.D3, BaudRate.BAUD_RATE115200)
serial.redirect(pins.D4, pins.D5, BaudRate.BAUD_RATE115200)
serial.redirect(pins.D6, pins.D7, BaudRate.BAUD_RATE115200)
serial.redirect(pins.D8, pins.D9, BaudRate.BAUD_RATE115200)
serial.redirect(pins.D10, pins.D11, BaudRate.BAUD_RATE115200)
serial.redirect(pins.D12, pins.D13, BaudRate.BAUD_RATE115200)
serial.redirect(pins.SCL, pins.SDA, BaudRate.BAUD_RATE115200)

def on_forever():
    pass
forever(on_forever)
