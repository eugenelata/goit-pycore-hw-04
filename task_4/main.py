def parse_input(user_input: str):
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:]
    return cmd, args


def add_contact(args, contacts: dict) -> str:
    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts: dict) -> str:
    name, phone = args
    if name not in contacts:
        return "Contact not found."
    contacts[name] = phone
    return "Contact updated."


def show_phone(args, contacts: dict) -> str:
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    return format_phone(contacts[name])


def format_phone(raw: str) -> str:
    s = raw.strip()

    cleaned = []
    for ch in s:
        if ch.isdigit() or ch == "+":
            cleaned.append(ch)
    s = "".join(cleaned)

    if s.count("+") > 0:
        s = "+" + s.replace("+", "")

    digits = s[1:] if s.startswith("+") else s

    if digits.startswith("380") and len(digits) == 12:
        rest = digits[3:]
        return f"+380 {rest[0:2]} {rest[2:5]} {rest[5:7]} {rest[7:9]}"

    if digits.startswith("0") and len(digits) == 10:
        rest = digits[1:]
        return f"+380 {rest[0:2]} {rest[2:5]} {rest[5:7]} {rest[7:9]}"

    if digits.isdigit():
        if len(digits) <= 4:
            return digits
        if 5 <= len(digits) <= 7:
            return f"{digits[:-3]} {digits[-3:]}"
        if 8 <= len(digits) <= 10:
            return f"{digits[:-6]} {digits[-6:-3]} {digits[-3:]}"
        parts = []
        while digits:
            parts.append(digits[-3:])
            digits = digits[:-3]
        return " ".join(reversed(parts))

    return raw.strip()


def show_all(contacts: dict) -> str:
    if not contacts:
        return "No contacts saved."

    items = sorted(contacts.items(), key=lambda x: x[0].lower())
    rows = [(str(i), name, format_phone(phone)) for i, (name, phone) in enumerate(items, start=1)]

    headers = ("ID", "Name", "Phone")
    col_widths = [
        max(len(headers[0]), max(len(r[0]) for r in rows)),
        max(len(headers[1]), max(len(r[1]) for r in rows)),
        max(len(headers[2]), max(len(r[2]) for r in rows)),
    ]

    def line(left, fill, sep, right):
        return (
            left
            + fill * (col_widths[0] + 2) + sep
            + fill * (col_widths[1] + 2) + sep
            + fill * (col_widths[2] + 2)
            + right
        )

    def fmt_row(a, b, c):
        return (
            f"│ {a:>{col_widths[0]}} │ "
            f"{b:<{col_widths[1]}} │ "
            f"{c:<{col_widths[2]}} │"
        )

    top = line("┌", "─", "┬", "┐")
    mid = line("├", "─", "┼", "┤")
    bot = line("└", "─", "┴", "┘")

    out = []
    out.append(f"Contacts: {len(rows)}")
    out.append(top)
    out.append(fmt_row(*headers))
    out.append(mid)
    out.extend(fmt_row(*r) for r in rows)
    out.append(bot)

    return "\n".join(out)


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            if len(args) != 2:
                print("Invalid command.")
                continue
            print(add_contact(args, contacts))

        elif command == "change":
            if len(args) != 2:
                print("Invalid command.")
                continue
            print(change_contact(args, contacts))

        elif command == "phone":
            if len(args) != 1:
                print("Invalid command.")
                continue
            print(show_phone(args, contacts))

        elif command == "all":
            if args:
                print("Invalid command.")
                continue
            print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()