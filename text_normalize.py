
# Усі символи, які вважаємо апострофом
APOSTROPHES = ["’", "ʼ", "`", "‘", "´"]

# Розділові знаки, які обрізаємо з країв слова
PUNCTUATION = ".,:;!?\"'«»„“”()[]{}<>—–-…/\\|*#№%+=_~^&@$"


def normalize(text):
    # 1. нижній регістр
    text = text.lower()

    # 2. один вид апострофа
    for symbol in APOSTROPHES:
        text = text.replace(symbol, "'")

    # 3-4. розбиваємо на слова і чистимо краї кожного слова
    clean_words = []
    for word in text.split():
        word = word.strip(PUNCTUATION)
        if word != "":
            clean_words.append(word)

    return " ".join(clean_words)
