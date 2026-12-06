import logging
import sys
from datetime import datetime
from typing import TextIO

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class ConsolePrinter:
    def __init__(self, stream: TextIO = sys.stdout, prefix: str = "[OUTPUT]") -> None:
        self.stream = stream
        self.prefix = prefix
        self.history: list[dict[str, str]] = []

    def format_message(self, message: str, uppercase: bool = False) -> str:
        cleaned = message.strip()
        if uppercase:
            cleaned = cleaned.upper()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"{self.prefix} ({timestamp}) {cleaned}"

    def print_statement(self, message: str, uppercase: bool = False) -> None:
        if not message or not message.strip():
            logging.warning("Skipped empty print statement.")
            return

        formatted = self.format_message(message, uppercase=uppercase)
        self.stream.write(f"{formatted}\n")
        self.stream.flush()
        self.history.append({"raw": message, "formatted": formatted})

    def print_batch(self, messages: list[str], uppercase: bool = False) -> None:
        for msg in messages:
            self.print_statement(msg, uppercase=uppercase)

    def show_history(self) -> None:
        logging.info(f"Total statements printed: {len(self.history)}")
        for index, entry in enumerate(self.history, start=1):
            print(f"{index}. {entry['formatted']}")


def main() -> None:
    logging.info("Initializing ConsolePrinter...")
    printer = ConsolePrinter(prefix="[APP]")

    printer.print_statement("print statement")

    sample_messages = [
        "System check passed",
        "Loading user session",
        "Ready for input",
    ]
    printer.print_batch(sample_messages)
    printer.print_statement("critical alert", uppercase=True)
    printer.show_history()

    logging.info("Execution finished.")


if __name__ == "__main__":
    main()
