def main():
  print("Hello learners!")
import json
import urllib.error
import urllib.request

API_URL = "https://jsonplaceholder.typicode.com/posts/{}"

LOCAL_DISHES = {
    1: {
        "id": 1,
        "name": "Bandeja Paisa",
        "region": "Antioquia",
        "description": "Frijoles, arroz, carne molida, chicharrón, huevo, aguacate y arepa.",
    },
    5: {
        "id": 5,
        "name": "Ajiaco Santafereño",
        "region": "Cundinamarca / Bogotá",
        "description": "Sopa con tres tipos de papa, pollo, guascas, alcaparras y crema de leche.",
    },
    15: {
        "id": 15,
        "name": "Lechona Tolimense",
        "region": "Tolima",
        "description": "Cerdo relleno de arroz, arveja y especias horneado lentamente.",
    },
}


def _fallback_dish(num: int) -> dict:
    if num in LOCAL_DISHES:
        return dict(LOCAL_DISHES[num])
    return {
        "id": num,
        "name": f"Plato Típico #{num}",
        "region": "Colombia",
        "description": "Plato representativo de la gastronomía nacional.",
    }


def dish_fetch(num: int) -> dict:
    dish_id = int(num)
    base_dish = _fallback_dish(dish_id)

    try:
        req = urllib.request.Request(
            API_URL.format(dish_id),
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=4) as response:
            raw_body = response.read().decode("utf-8")
            payload = json.loads(raw_body)

        if isinstance(payload, dict):
            return {
                "id": dish_id,
                "name": base_dish["name"],
                "region": base_dish["region"],
                "description": base_dish["description"],
                "api_title": str(payload.get("title", "")).strip(),
                "api_body": str(payload.get("body", "")).strip(),
            }
    except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError):
        pass

    return base_dish


def format_dish_output(dish: dict) -> str:
    lines = [
        f"ID: {dish.get('id')}",
        f"Plato: {dish.get('name')}",
        f"Región: {dish.get('region', 'Colombia')}",
        f"Descripción: {dish.get('description', '')}",
    ]
    if dish.get("api_title"):
        lines.append(f"Dato JSON (API): {dish['api_title']}")
    return "\n".join(lines)


def main() -> None:
    print("=== Menú de Platos Típicos ===")
    user_input = input("Ingresa un número de plato (ej. 1, 5, 15): ").strip()

    if not user_input:
        print("No se ingresó ningún número.")
        return

    try:
        num = int(user_input)
    except ValueError:
        print("Entrada inválida: debes ingresar un número entero.")
        return

    dish = dish_fetch(num)
    print("\n--- Resultado ---")
    print(format_dish_output(dish))


if __name__ == "__main__":
    main()
if __name__=="__main__":
  main()
