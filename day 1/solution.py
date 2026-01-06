import os
from pathlib import Path

print("cwd:", os.getcwd())

def import_input(filename: str) -> list[str]:
    path = Path(__file__).parent / f"{filename}.txt"
    return path.read_text().splitlines()

def determine_direction(instruction: str) -> int:
    if instruction[0] == 'L':
        return -1
    elif instruction[0] == 'R':
        return 1
    else:
        raise Exception(f"{instruction[0]} should be 'L' or 'R'! {instruction[0]} is not a direction!")

def generate_password(instructions: list[str], start_value: int = 50) -> int:
    value = start_value
    password = 0

    for step in instructions:
        direction = determine_direction(step)
        
        amount = int(step[1:])
        value = (value + amount * direction) % 100

        if value == 0:
            password += 1
    
    return password

def generate_password_0x434C49434B(instructions: list[str], start_value: int = 50) -> int:
    # als ie van teken wisseld gaat ie langs 0
    # bij een stap als L345 is het eigenlijk: 3 keer 0 en L45
    value = start_value
    password = 0

    for step in instructions:
        direction = determine_direction(step)

        amount = int(step[1:])
        hundreds = amount // 100
        rest = amount % 100

        old_value = value
        value = value + rest * direction

        if old_value * value < 0 or value == 0:
            password += 1
        elif value >= 100:
            password += 1
        
        password += hundreds

        # print(f"{old_value=}, {value=}")

        value = value % 100
    
    return password

INPUT = import_input(filename="INPUT")

# INPUT = ['L68', 'L30', 'R48', 'L5', 'R60', 'L55', 'L1', 'L99', 'R14', 'L82']

password = generate_password_0x434C49434B(instructions=INPUT, start_value=50)
print(password)