def calculate_area(length, width):
    if length < 0 or width < 0:
        raise ValueError("Dimensions must be positive")
    return length * width


def calculate_force(mass, acceleration):
    return mass * acceleration


def is_valid_section(section_type):
    return section_type in ["I", "T", "C", "L"]
