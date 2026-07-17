"""
CIP 2026 Time Capsule
A chain of messages from Code in Place 2026 students.
Each person can read the chain and add their own message.
"""
import base64
import zlib
import time

SEPARATOR = "<<<MSG>>>"
FIELD_SEP = "<<<FLD>>>"

# ═══════════════════════════════════════════════════════
# HOST: Paste each person's code here as they share them.
# ═══════════════════════════════════════════════════════
ENCODED_MESSAGES = [
    "eJw9jTEOgkAUBa/yLoBBjFaERkMksfAKX/Yja3b3k90Vwh20sbPiihxBQmE7mcmc9YNuKClqS3mel5dTURRZmh2SdJ/stn9UoZGnU+hYOsNovFhwz35ELd6xhzSILWMQbxSGVmBJMeyiMhsYDgFkxDG0W8WWvOIQYcWyi2GDY3XFnfq1IQSuZdk1ZLUZMU+v9zx9vj9KnTzV",
    "eJxNUdFK5EAQfPcr6m0VYjDCrSDLiihC5B4OXPS5TTrJkMnM0tNDyN9fJ3eKMDA9TVV1dc0bjWmgCe9OZx5JcJnixCrRe5a7u6vD4fDy+/l4PN7e3O6vb+xU363T4BImTol6hpWf7EKPWZwqB8SA1xwYVYGVC1JU1X316zyhfjuVOEVQWKIhhKldmfpTLwo0osuaha1ZYIgzyGpDhT49oNZdsgdjj5l5ROzwFFuuwx9PDZt2C/J+Q/yjoIZnkqAFmizCQf2Cejeh2pfbTT5FzFHG1YzZJ6TYOPI2vnWEsyftokwQ1w+KEOfCAKa5GknMm0On6COn8qJux62xLsHsiy8TBpwwkLQFPrOu9padbfV/bFmWeBwuPtgbw+KZaUnr6mfLYEFSEs1nC7qxTzKt3DQWV5f9tm6NntVcN1kZvRPfiWPr3z//BfJSo/Q="
]

##### Data encoder/decoder and prepare
def encode(data):
    compressed = zlib.compress(data.encode())
    return base64.b64encode(compressed).decode()


def decode(code):
    compressed = base64.b64decode(code.encode())
    return zlib.decompress(compressed).decode()


def parse_message(raw):
    parts = raw.split(FIELD_SEP)
    if len(parts) == 3:
        return {
            "name": parts[0].strip(),
            "date": parts[1].strip(),
            "text": parts[2].strip()
        }
    return None


def parse_messages(raw):
    if raw.strip() == "":
        return []
    messages = []
    for block in raw.split(SEPARATOR):
        if block.strip() == "":
            continue
        parts = block.split(FIELD_SEP)
        if len(parts) == 3:
            messages.append({
                "name": parts[0].strip(),
                "date": parts[1].strip(),
                "text": parts[2].strip()
            })
    return messages


def serialize_messages(messages):
    blocks = []
    for m in messages:
        blocks.append(m["name"] + FIELD_SEP + m["date"] + FIELD_SEP + m["text"])
    return SEPARATOR.join(blocks)


def load_encoded_messages():
    messages = []
    for code in ENCODED_MESSAGES:
        try:
            raw = decode(code)
            if SEPARATOR in raw:
                messages += parse_messages(raw)
            else:
                m = parse_message(raw)
                if m:
                    messages.append(m)
        except:
            pass
    return messages


def print_divider():
    print("  " + "-" * 55)


def print_messages(messages):
    if len(messages) == 0:
        print("\n  No messages yet. Be the first!\n")
        return
    print(f"\n  [*] {len(messages)} message(s) in this capsule:\n")
    for i in range(len(messages)):
        m = messages[i]
        print_divider()
        print(f"  [{i+1}] {m['name']}  |  {m['date']}")
        print()
        for line in m["text"].split("\n"):
            print(f"      {line}")
    print_divider()


def write_message():
    print("\n  Write your message about Code in Place 2026.")
    print("  Type each line and press Enter. Type 'done' when finished.\n")
    lines = []
    while True:
        line = input("  > (type 'done' to finish): ").strip()
        if line.lower() == "done":
            break
        lines.append(line)
    return "\n".join(lines)


def get_date():
    t = time.localtime()
    return f"{t.tm_year}-{str(t.tm_mon).zfill(2)}-{str(t.tm_mday).zfill(2)}"


def main():
    print()
    print("  ╔═══════════════════════════════════════════════╗")
    print("  ║         CIP 2026 Time Capsule                 ║")
    print("  ║   Leave your mark. Pass the code forward.     ║")
    print("  ╚═══════════════════════════════════════════════╝")

    messages = load_encoded_messages()

    print("\n  Do you have a capsule code to load?")
    has_code = input("  (yes/no): ").strip().lower()

    if has_code == "yes":
        code = input("\n  Paste the code: ").strip()
        try:
            raw = decode(code)
            messages += parse_messages(raw)
            print("\n  [OK] : Capsule loaded successfully!")
        except:
            print("\n  [ERR] : Invalid code. Starting fresh.")

    print_messages(messages)

    print("\n  Would you like to add your message?")
    add = input("  (yes/no): ").strip().lower()

    if add == "yes":
        name = input("\n  Your name or alias: ").strip()
        if name == "":
            name = "Anonymous"
            print(" ", name)
        text = write_message()

        if text.strip() != "":
            new_message = {
                "name": name,
                "date": get_date(),
                "text": text
            }
            print("\n  [ADD] : Message added to the capsule!")
        else:
            print("\n  No message written.")
            return
    else:
        print("\n  Thanks for reading the capsule!")
        return

    print("\n  ╔═══════════════════════════════════════════════╗")
    print("  ║              YOUR CAPSULE CODE                ║")
    print("  ║     Copy the following code and share it      ║")
    print("  ║           on the CIP 2026 post.               ║")
    print("  ╚═══════════════════════════════════════════════╝\n")
    print(encode(new_message["name"] + FIELD_SEP + new_message["date"] + FIELD_SEP + new_message["text"]))
    print("\n  [*] Share this code with the CIP 2026 community!")
    print()

if __name__ == "__main__":
    main()