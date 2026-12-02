import csv
import json
import yaml

import xml.etree.ElementTree as ET

from pathlib import Path
from src.CasinoSystem.repositories.user_repository import get_all_with_relations


OUT_DIR = Path(__file__).resolve().parent.parent / "out"


# Преобразование вложенных данных в плоскую структуру для CSV
def flatten(data, parent_key="", separator="."):
    result = {}

    for key, value in data.items():
        new_key = f"{parent_key}{separator}{key}" if parent_key else key

        if isinstance(value, dict):
            result.update(flatten(value, new_key, separator))

        elif isinstance(value, list):
            result[new_key] = json.dumps(
                value, ensure_ascii=False
            )

        else:
            result[new_key] = value

    return result


# Универсальное создание XML
def build_xml(parent, data):
    if isinstance(data, dict):
        for key, value in data.items():
            element = ET.SubElement(parent, str(key))
            build_xml(element, value)

    elif isinstance(data, list):
        for value in data:
            element = ET.SubElement(parent, "item")
            build_xml(element, value)

    else:
        parent.text = "" if data is None else str(data)


def export_users():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    users = get_all_with_relations()

    # JSON
    with open(OUT_DIR / "data.json", "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)

    # CSV
    flat_users = [flatten(user) for user in users]

    if flat_users:
        fields = list(dict.fromkeys(
            key for user in flat_users for key in user
        ))

        with open(
                OUT_DIR / "data.csv",
                "w",
                encoding="utf-8-sig",
                newline=""
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(flat_users)

    # XML
    root = ET.Element("users")

    for user in users:
        user_element = ET.SubElement(root, "user")
        build_xml(user_element, user)

    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")

    tree.write(
        OUT_DIR / "data.xml",
        encoding="utf-8",
        xml_declaration=True
    )

    # YAML
    with open(OUT_DIR / "data.yaml", "w", encoding="utf-8") as file:
        yaml.safe_dump(
            users,
            file,
            allow_unicode=True,
            sort_keys=False
        )

    print("Экспорт данных успешно завершён!")
