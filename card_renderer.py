from PIL import Image, ImageDraw, ImageFont

# Function to create a card
def create_card(card_data, image_path):

	card = Image.open("card_templates/fire_card.jpg")
	animal = Image.open(image_path)

	# Resize the animal image and paste it into the empty space for card art
	animal = animal.resize((344,227))
	card.paste(animal,(38,64))

	draw = ImageDraw.Draw(card)

	# Font for card name
	name_font = ImageFont.truetype("gill-sans-2/GillSans Condensed Bold.otf", 30)
	# Font for card move names
	move_font = ImageFont.truetype("gill-sans-2/GillSans Condensed Bold.otf", 26)


	# Draw Name
	draw.text((101, 30), card_data["name"], font = name_font, fill = "black")

	# Draw HP value
	# Text ends at x=363
	###hp_val = "20"
	bbox = draw.textbbox((0, 0), card_data["hp"], font = name_font)
	hp_width = bbox[2] - bbox[0]
	draw.text((363 - hp_width, 30), card_data["hp"], font = name_font, fill = "black")

	# Draw Moves
	# Move1 = 112, 354
	# Move2 = 112, 426
	draw.text((112, 354), card_data["move1"], font = move_font, fill = "black")
	draw.text((112, 426), card_data["move2"], font = move_font, fill = "black")

	# Move dmg ends at x=395
	bbox = draw.textbbox((0, 0), card_data["move1_dmg"], font = move_font)
	dmg_width = bbox[2] - bbox[0]
	draw.text((395 - dmg_width, 354), card_data["move1_dmg"], font = move_font, fill = "black")

	bbox = draw.textbbox((0, 0), card_data["move2_dmg"], font = move_font)
	dmg_width = bbox[2] - bbox[0]
	draw.text((395 - dmg_width, 426), card_data["move2_dmg"], font = move_font, fill = "black")

	card.save("output.png")
