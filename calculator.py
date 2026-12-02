"""آلة حاسبة بسيطة تدعم العربية والإنجليزية."""

from math import isfinite


MESSAGES = {
    "ar": {
        "title": "آلة حاسبة بسيطة",
        "choose_language": "اختر اللغة / Choose a language (1 للعربية / 2 for English): ",
        "invalid_language": "يرجى اختيار 1 أو 2 / Please choose 1 or 2.",
        "first_number": "أدخل الرقم الأول: ",
        "operator": "اختر العملية (+، -، *، /): ",
        "second_number": "أدخل الرقم الثاني: ",
        "invalid_number": "إدخال غير صالح. أدخل رقمًا مثل 12 أو 3.5.",
        "invalid_operator": "العملية غير مدعومة. استخدم + أو - أو * أو /.",
        "division_by_zero": "لا يمكن القسمة على صفر.",
        "result_overflow": "النتيجة كبيرة جدًا لعرضها.",
        "result": "النتيجة:",
    },
    "en": {
        "title": "Simple Calculator",
        "choose_language": "Choose a language (1 for Arabic, 2 for English): ",
        "invalid_language": "Please choose 1 or 2.",
        "first_number": "Enter the first number: ",
        "operator": "Choose an operation (+, -, *, /): ",
        "second_number": "Enter the second number: ",
        "invalid_number": "Invalid input. Enter a number such as 12 or 3.5.",
        "invalid_operator": "Unsupported operation. Use +, -, *, or /.",
        "division_by_zero": "Cannot divide by zero.",
        "result_overflow": "The result is too large to display.",
        "result": "Result:",
    },
}


def choose_language():
    """اعرض النتيجة باللغة التي يختارها المستخدم."""
    while True:
        choice = input(MESSAGES["ar"]["choose_language"]).strip().lower()
        if choice == "1":
            return "ar"
        if choice == "2":
            return "en"
        print(MESSAGES["ar"]["invalid_language"])


def read_number(prompt, messages):
    """اقرأ رقمًا صالحًا، واطلبه مجددًا عند وجود خطأ."""
    while True:
        try:
            number = float(input(prompt).strip())
        except ValueError:
            print(messages["invalid_number"])
            continue

        if not isfinite(number):
            print(messages["invalid_number"])
            continue

        return number


def calculate(first_number, operator, second_number):
    """نفّذ العملية الحسابية المطلوبة من دون استخدام eval."""
    if operator == "+":
        result = first_number + second_number
    elif operator == "-":
        result = first_number - second_number
    elif operator == "*":
        result = first_number * second_number
    elif operator == "/":
        if second_number == 0:
            raise ZeroDivisionError
        result = first_number / second_number
    else:
        raise ValueError("Unsupported operator")

    if not isfinite(result):
        raise OverflowError

    return result


def format_result(number):
    """تجنّب إظهار .0 عندما تكون النتيجة عددًا صحيحًا."""
    if number.is_integer():
        return str(int(number))
    return format(number, ".15g")


def main():
    """شغّل الآلة الحاسبة من سطر الأوامر."""
    language = choose_language()
    messages = MESSAGES[language]

    print(f"\n=== {messages['title']} ===")
    first_number = read_number(messages["first_number"], messages)
    operator = input(messages["operator"]).strip()

    if operator not in {"+", "-", "*", "/"}:
        print(messages["invalid_operator"])
        return

    second_number = read_number(messages["second_number"], messages)

    try:
        result = calculate(first_number, operator, second_number)
    except ZeroDivisionError:
        print(messages["division_by_zero"])
        return
    except OverflowError:
        print(messages["result_overflow"])
        return

    print(f"{messages['result']} {format_result(result)}")


if __name__ == "__main__":
    main()
