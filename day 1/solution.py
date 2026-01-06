def import_input(filename: str) -> list[str]:
    with open(f"{filename}.txt", "r") as f:
        lines = f.read().splitlines()
    return lines

def generate_password(instructions: list[str], start_value: int = 50) -> int:
    value = start_value
    password = 0

    for step in instructions:
        if step[0] == 'L':
            direction = -1
        elif step[0] == 'R':
            direction = 1
        else:
            raise Exception(f"{step[0]} should be 'L' or 'R'! {step[0]} is not a direction!")
        
        amount = int(step[1:])
        value = (value + amount * direction) % 100

        if value == 0:
            password += 1
    
    return password

INPUT = import_input(filename="INPUT")

# INPUT = ['L68', 'L30', 'R48', 'L5', 'R60', 'L55', 'L1', 'L99', 'R14', 'L82']

password = generate_password(instructions=INPUT, start_value=50)
print(password)