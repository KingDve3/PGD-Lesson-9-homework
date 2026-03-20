import pgzrun
import random

WIDTH = 800
HEIGHT = 600

start_speed=10
items = ["apple", "burger", "chocolate", "pineapple", "pizza", "Salad"]

FINAL_LEVEL = 4
current_level = 1

game_over = False

game_complete = False

items = []
animations = []

def draw():
    global items, current_level, game_over, game_complete
    screen.clear()
    screen.blit("bground", (0,0))
    if game_over:
        display_message("GAME OVER", "Try again.")
    elif game_complete:
        display_message("YOU WON!", "Well done.")
    else:
        for item in items:
            item.draw()

def display_message(heading, sub_heading):
    screen.draw.text(heading, fontsize=50, cenre=(450,250), color="violet")
    screen.draw.text(sub_heading, fontsize=30, center=(430,330),color="orange")

 def update():
    global items
    if len(items) == 0:
        items = make_items(current_level)

def make_items(number_of_extra_items):
    items_to_create = get_option_to create(number_of_extra_items) 
    new_items = create_items(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items

def get_option_to_create(number_of_extra_items):
    items_to_create = ["paper"]

    for i in range(0, number_of_extra_items):
        random_option = random.choice(ITEMS)
        items_to_create.append(random_option)

    return items_to_create


def create_items(items_to_create):
    new_items = []
    for option in items_to_create:
        item = Actor(option + "img")
        new_items.append(item)
    return new_items


def layout_items(items_to_layout):
    number_of_ga


















