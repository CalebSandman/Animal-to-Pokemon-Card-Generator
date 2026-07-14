from openai import OpenAI
import json

# Groq is free to use (get a key at https://console.groq.com/keys) and
# exposes an OpenAI-compatible API, so we just point the OpenAI client
# at Groq's base URL instead of OpenAI's.
client = OpenAI(
	api_key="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",
	base_url="https://api.groq.com/openai/v1",
)

def generate_card_data(species):

	prompt = f"""
	You are a Pokemon-style trading card designer.

	Create a card for the animal: {species}

	When choosing the type, only choose from the Pokemon TCG types and not the types in the videogames. The types are: Grass, Fire, Water, Lightning, Psychic, Fighting, Darkness, Metal, Dragon, Colorless.
	When choosing the HP value, choose a number no less than 50 and no more than 250. Associate the HP value with the animal's relative durability and how deadly injuries can be.
	When choosing the move names and damage, base the moves off of the animal's hunting or defensive startagies. You are allowed to have only one move. If there is a move 2, the damage must be higher than move 1.

	Return ONLY JSON, with no extra commentary or markdown formatting:

	{{
		"name": "",
		"type": "",
		"hp": "",
		"move1": "",
		"move1_dmg": "",
		"move2": "",
		"move2_dmg": ""
	}}
	"""

	response = client.chat.completions.create(
		model="openai/gpt-oss-20b",
		messages=[
			{
				"role": "user",
				"content": prompt
			}
		],
		response_format={"type": "json_object"},
	)

	content = response.choices[0].message.content

	return json.loads(content)
