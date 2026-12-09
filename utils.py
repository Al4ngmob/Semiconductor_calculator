import math
import sys
import threading


def press_enter_to_continue(prompt="Press Enter to continue...", interval=0.5):
    stop_event = threading.Event()

    def blink():
        sys.stdout.write("\033[?25l")  # Hide cursor for a cleaner look
        visible = True
        while not stop_event.is_set():
            if visible:
                sys.stdout.write(f"\r{prompt}")
            else:
                sys.stdout.write("\r" + " " * len(prompt))
            sys.stdout.flush()
            visible = not visible
            stop_event.wait(interval)  # Exits immediately when Enter is pressed

    thread = threading.Thread(target=blink, daemon=True)
    thread.start()

    try:
        input()  # Blocks main thread until user presses Enter
    finally:
        stop_event.set()
        thread.join()
        # Clear the prompt line and restore the terminal cursor
        sys.stdout.write("\r" + " " * len(prompt) + "\r\033[?25h")
        sys.stdout.flush()

def get_float_input(
    prompt: str = "", default: float = 0.0, allow_zero: bool = True
) -> float:
    while True:
        raw = input(prompt).strip()
        if raw == "" and allow_zero:
            return default
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input: not a number. Please try again.")
            continue

        if not math.isfinite(value):
            print("Invalid input: enter a real finite number.")
            continue

        if allow_zero and value < 0:
            print("Invalid input: value cannot be negative. Try again.")
            continue
        elif not allow_zero and value <= 0:
            print("Invalid input: value must be greater than 0. Try again.")
            continue

        return value
