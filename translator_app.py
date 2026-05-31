from googletrans import Translator
from googletrans.constants import LANGUAGES


translator = Translator()


def get_language_code(lang):
    """
    Допоміжна функція.
    Приймає назву мови або код мови і повертає код мови.
    Наприклад:
    English -> en
    en -> en
    EN -> en
    """
    if not isinstance(lang, str) or lang.strip() == "":
        return None

    lang = lang.strip().lower()

    if lang in LANGUAGES:
        return lang

    for code, language_name in LANGUAGES.items():
        if lang == language_name.lower():
            return code

    return None


def TransLate(str, lang):
    """
    Функція перекладу тексту.
    str - текст, який потрібно перекласти.
    lang - мова перекладу: назва мови або ISO-код.
    """
    try:
        code = get_language_code(lang)

        if code is None:
            return f"Помилка: мову '{lang}' не знайдено."

        result = translator.translate(str, dest=code)
        return result.text

    except Exception as error:
        return f"Помилка перекладу: {error}"


def LangDetect(txt):
    """
    Функція визначення мови тексту.
    Повертає мову тексту та confidence.
    """
    try:
        return translator.detect(txt)

    except Exception as error:
        return f"Помилка визначення мови: {error}"


def CodeLang(lang):
    """
    Функція повертає:
    - код мови, якщо передано назву мови;
    - назву мови, якщо передано код мови.
    """
    try:
        if not isinstance(lang, str) or lang.strip() == "":
            return "Помилка: некоректне значення мови."

        value = lang.strip().lower()

        if value in LANGUAGES:
            return LANGUAGES[value].capitalize()

        for code, language_name in LANGUAGES.items():
            if value == language_name.lower():
                return code

        return f"Помилка: мову '{lang}' не знайдено."

    except Exception as error:
        return f"Помилка обробки мови: {error}"


if __name__ == "__main__":
    txt = input("Введіть текст для перекладу: ")
    lang = input("Введіть мову перекладу, наприклад en або English: ")

    print("\nПочатковий текст:")
    print(txt)

    print("\nВизначення мови:")
    print(LangDetect(txt))

    print("\nПереклад:")
    print(TransLate(txt, lang))

    print("\nПеревірка CodeLang:")
    print("CodeLang('En') =", CodeLang("En"))
    print("CodeLang('English') =", CodeLang("English"))