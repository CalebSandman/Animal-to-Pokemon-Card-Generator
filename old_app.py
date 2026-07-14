from PIL import Image, ImageDraw, ImageFont

card = Image.open("fire_card.jpg")
animal = Image.open("test_img.jpg")

# Resize the animal image and paste it into the empty space for card art
animal = animal.resize((344,227))
card.paste(animal,(38,64))

draw = ImageDraw.Draw(card)

# Font for card name
name_font = ImageFont.truetype("gill-sans-2/GillSans Condensed Bold.otf", 30)
# Font for card move names
move_font = ImageFont.truetype("gill-sans-2/GillSans Condensed Bold.otf", 14)


# Draw Name
draw.text((101, 30),"Test Name",font = name_font, fill = "black")

# Draw HP value
# Text ends at x=363
hp_val = "20"
bbox = draw.textbbox((0, 0), hp_val, font = name_font)
hp_width = bbox[2] - bbox[0]
draw.text((363 - hp_width, 30), hp_val,font = name_font, fill = "black")

card.save("test_card.png")
