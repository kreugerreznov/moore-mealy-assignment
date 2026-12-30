import json
import sys


def simulate(machine, text):
    """Run the machine on text and return (path, output)."""
    states = machine["states"]            
    transitions = machine["transitions"]  

    current = machine["initial_state"]
    path = [current]
    output = states[current]

    for symbol in text:
        if symbol not in transitions[current]:
            raise ValueError(f"no transition from {current} on input '{symbol}'")
        current = transitions[current][symbol]
        path.append(current)
        output += states[current]

    return path, output


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "moore.json"
    with open(filename, encoding="utf-8") as file:
        machine = json.load(file)
    text = sys.argv[2] if len(sys.argv) > 2 else machine["test_string"]

    try:
        path, output = simulate(machine, text)
    except ValueError as error:
        sys.exit(f"Error: {error}")

    print("Input: ", text)
    print("Path:  ", " -> ".join(path))
    print("Output:", output)


if __name__ == "__main__":
    main()
