import pathlib

def total_salary (path:str) -> tuple[int, float]:
    try: 
        current_dir = pathlib.Path(__file__).parent
        file_path = current_dir / path
        
        total = 0
        count = 0
        average = 0

        with open (file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue


                parts = line.split(",")
                if len (parts) != 2:
                    continue

                salary = int(parts[1].strip())
                total += salary
                count += 1

        if count == 0:
            return (0, 0)
        
        average = round(total/count)
    
        return (
            count,
            total,
            average)

    except FileNotFoundError:
        return(0, 0)