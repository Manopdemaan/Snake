
# code uit de les

# demo_matrix/main.py           - SPI, Matrix8x8, brightness, set_rotation
# demo_pixels/main              - fill, pixel, show, main-structuur
# led_blink/main.py             - Pin(x, Pin.OUT), value(1)/value(0)
# keypad/main                   - ADC, read_u16, read_keypad-structuur
# helloworld/main.py            - toggle/sleep patroon



from machine import Pin, SPI, ADC
from time import sleep_ms
import max7219

# Dit is voor de lightjes matrix
# demo_matrix/main.py
spi = SPI(0, baudrate=10000000, polarity=1, phase=0, sck=Pin(2), mosi=Pin(3))
ss = Pin(5, Pin.OUT)

# [demo_matrix/main.py]
display = max7219.Matrix8x8(spi, ss, 1)
display.brightness(10)
display.set_rotation(270)

# [demo_matrix/main.py]
display.fill(0)
display.show()



# de keypad waardes heb ik zelf gemeten om vervolgens de movements te baseren daar uit

# [keypad/main (1).py]
adc = ADC(Pin(26))


def read_keypad():
    value = adc.read_u16()

    # Eigen code gemeten waardes van mijn keypad
    if value < 1500:                    # links is 36-816
        return "links"
    elif 8500 <= value <= 11000:        # boven is 9682-9890
        return "boven"
    elif 20000 <= value <= 23000:       # beneden is 21397-21653
        return "beneden"
    elif 31000 <= value <= 34000:       # rechts is 32439-32872
        return "rechts"
    else:                               # 5535 en 65535
        return None



# de score leds
# led_blink/main.py
led_pins = [
    Pin(10, Pin.OUT),
    Pin(11, Pin.OUT),
    Pin(12, Pin.OUT),
    Pin(13, Pin.OUT),
    Pin(14, Pin.OUT),
]


# led_blink/main.py
def update_score_leds(score):
    for i in range(5):
        if i < score:
            led_pins[i].value(1)
        else:
            led_pins[i].value(0)



# de variables voor het spel

player_x = 3
player_y = 3
food_x = 5
food_y = 5
score = 0
game_over = False
last_key = None


# voor de visuals

# demo_pixels/main
def draw_game():
    display.fill(0)
    display.pixel(food_x, food_y, 1)
    display.pixel(player_x, player_y, 1)
    display.show()



# het rsetten

# demo_matrix/main.py] + led_blink/main.py
def reset_game():
    global player_x, player_y, food_x, food_y, score, game_over
    player_x = 3
    player_y = 3
    food_x = 5
    food_y = 5
    score = 0
    game_over = False
    update_score_leds(0)
    display.fill(0)
    display.show()



# de main game

# demo_pixels/main  + keypad/main
def main():
    global player_x, player_y, food_x, food_y, score, game_over, last_key
    reset_game()

    while True:

        # om de game te eindigen
        if game_over:
            # [helloworld/main.py] toggle-patroon
            display.fill(0)
            display.show()
            sleep_ms(300)
            display.fill(1)
            display.show()
            sleep_ms(300)

            key = read_keypad()
            if key is not None:
                reset_game()
            continue

        # voor de input
        key = read_keypad()

        if key is not None and key != last_key:
            if key == "links":
                player_x -= 1
            elif key == "boven":
                player_y -= 1
            elif key == "beneden":
                player_y += 1
            elif key == "rechts":
                player_x += 1

            # grenzen 0..7 (8x8 matrix)
            if player_x < 0:
                player_x = 0
            if player_x > 7:
                player_x = 7
            if player_y < 0:
                player_y = 0
            if player_y > 7:
                player_y = 7

            # de eten
            if player_x == food_x and player_y == food_y:
                score += 1
                update_score_leds(score)
                if score == 1:
                    food_x, food_y = 1, 1
                elif score == 2:
                    food_x, food_y = 6, 1
                elif score == 3:
                    food_x, food_y = 1, 6
                elif score == 4:
                    food_x, food_y = 6, 6
                elif score == 5:
                    game_over = True
                    food_x, food_y = 0, 0

        last_key = key

        # [demo_pixels/main (1).py]
        draw_game()
        sleep_ms(150)


# demo_pixels/main / [demo_text/main
if __name__ == "__main__":
    main()