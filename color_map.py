# Maps colors to motor instructions
COLOR_TO_INSTRUCTION = {
    "White": "BB",
    "Red": "CC",
    "Yellow": "DD",
    "Purple": "EE",
    "Green": "FF",
    "Blue": "GG",
    "Pink": "HH",
    "Orange": "II",
    "Black": "JJ",
}

def get_instruction(color):
    return COLOR_TO_INSTRUCTION.get(color, None)