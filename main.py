import mido


def print_message(msg):
    if msg.type is not 'clock':
        print(msg)


def main():
    print("Hello from midi-test!")
    print(mido.get_input_names()) # type: ignore

    nanokey: str = "nanoKEY Fold KEYBOARD/CTRL"
    nts: str = "NTS-1 digital kit mkII NTS-1 digital kit _ MIDI IN"


    with mido.open_input(nts) as inport: # type: ignore
        for msg in inport:
            print_message(msg)


if __name__ == "__main__":
    main()
