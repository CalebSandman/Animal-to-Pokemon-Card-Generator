from data_generator import generate_card_data
from card_renderer import create_card

species = "White Ibis"

# Ask AI for card info
card = generate_card_data(species)

print(card) #terminal

create_card(card, "test_img.jpg")
