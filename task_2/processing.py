from pathlib import Path


def get_cats_info(path):
    cats = []

    try:
        file_path = Path(path)

        if not file_path.is_absolute():
            file_path = Path(__file__).parent / file_path

        with open(file_path, "r", encoding="utf-8") as fh:
            for raw_line in fh:
                raw_line = raw_line.strip()
                if not raw_line:
                    continue

                parts = raw_line.split(",")
                if len(parts) != 3:
                    continue  
                
                cat_id, name, age = (p.strip() for p in parts)

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age,
                })

        return cats

    except FileNotFoundError:
        return []