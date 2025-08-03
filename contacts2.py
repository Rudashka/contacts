from pprint import pprint
import csv
import re

# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
pprint(contacts_list)

def format_phone(phone):
    if not phone:
        return phone
    pattern = r"(\+7|8)\s?\((\d{3})\)\s?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})(\s?\(?(доб\.?)\s?(\d+)\)?)?"
    formatted = r'+7(\2)\3-\4-\5'
    result = re.sub(pattern, formatted, phone, flags=re.IGNORECASE)

    if 'доб' in phone.lower():
        match = re.search(r'доб\.?\s*(\d+)', phone, re.IGNORECASE)
        if match:
            result += f' доб.{match.group(1)}'
    return result

def process_contacts(contacts):
    contacts_dict = {}
    for contact in contacts[1:]:
        parts = ' '.join(contact[:3]).split()
        lastname = parts[0] if parts else ''
        firstname = parts[1] if len(parts) > 1 else ''
        surname = parts[2] if len(parts) > 2 else ''

        # Ключ для объединения
        key = (lastname.lower(), firstname.lower())

        # Создаем или обновляем запись
        if key in contacts_dict:
            # Обновляем только пустые поля
            for i in range(len(contact)):
                if not contacts_dict[key][i] and contact[i]:
                    contacts_dict[key][i] = contact[i]
        else:
            contacts_dict[key] = [
                lastname,
                firstname,
                surname,
                *contact[3:]
            ]

    # Форматируем телефоны
    result = [contacts[0]]
    for contact in contacts_dict.values():
        contact[5] = format_phone(contact[5])
        result.append(contact)

    return result

if __name__ == '__main__':
    processed = process_contacts(contacts_list)

    with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(processed)

    for contact in processed:
        print(contact)