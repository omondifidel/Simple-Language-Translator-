from translate import Translator

translator = Translator(to_lang = "zh")

try:
	with open('./textfile', mode = 'r') as my_file:
		text = my_file.read()
		translation = translator.translate(text)
		print(translation)
except FileNotFoundError as e:
		print("Check your File Path. ")

	