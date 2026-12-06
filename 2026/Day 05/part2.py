#!/usr/bin/env python3

import abc
import argparse
import functools
import logging
import pathlib
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from typing import override


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     description='Advent of Code 2026 Day 05 Part 2 Solution')

    parser.add_argument('-d', '--debug', action='store_true', help='show debug logs')
    parser.add_argument('input_file', metavar='input-file', nargs='?', type=pathlib.Path,
                        default=pathlib.Path('input.txt'), help='input file')

    args = parser.parse_args()
    return args


class Button(abc.ABC):
    @abc.abstractmethod
    def press(self, current_value: int) -> int:
        ...

    @staticmethod
    def from_string(button_str: str) -> 'Button':
        if value_match := re.match(r'^\[(\d+)\]$', button_str):
            return ValueButton(int(value_match.group(1)))
        elif multiply_match := re.match(r'^\[\*(\d+)\]$', button_str):
            return MultiplyButton(int(multiply_match.group(1)))
        elif divide_match := re.match(r'^\[\/(\d+)\]$', button_str):
            return DivideButton(int(divide_match.group(1)))
        elif replace_match := re.match(r'^\[(\d+)->(\d+)\]$', button_str):
            return ReplaceButton(int(replace_match.group(1)), int(replace_match.group(2)))
        elif button_str == '[oct]':
            return OctalButton()
        elif button_str == '[bksp]':
            return BackspaceButton()
        else:
            raise ValueError(f'Invalid button string: {button_str}')


class ValueButton(Button):
    value: int

    def __init__(self, value: int) -> None:
        if value < 0:
            raise ValueError(f'Invalid negative value: {value}')
        self.value = value

    def __repr__(self) -> str:
        return (f'[{self.value}]')

    @override
    def press(self, current_value: int) -> int:
        if current_value == 0:
            return self.value
        new_value: int = current_value * 10 + self.value
        return current_value if new_value > Microwave.MAX_VALUE else new_value


class MultiplyButton(Button):
    multiplier: int

    def __init__(self, multiplier: int) -> None:
        self.multiplier = multiplier

    def __repr__(self) -> str:
        return (f'[*{self.multiplier}]')

    @override
    def press(self, current_value: int) -> int:
        new_value: int = current_value * self.multiplier
        return current_value if new_value > Microwave.MAX_VALUE else new_value


class DivideButton(Button):
    divisor: int

    def __init__(self, divisor: int) -> None:
        if divisor == 0:
            raise ValueError(f'Invalid zero divisor: {divisor}')
        self.divisor = divisor

    def __repr__(self) -> str:
        return (f'[/{self.divisor}]')

    @override
    def press(self, current_value: int) -> int:
        return current_value // self.divisor


class ReplaceButton(Button):
    old_value: int
    new_value: int

    def __init__(self, old_value: int, new_value: int) -> None:
        self.old_value = old_value
        self.new_value = new_value

    def __repr__(self) -> str:
        return (f'[{self.old_value}->{self.new_value}]')

    @override
    def press(self, current_value: int) -> int:
        return int(str(current_value).replace(str(self.old_value), str(self.new_value)))


class OctalButton(Button):
    def __repr__(self) -> str:
        return '[oct]'

    @override
    def press(self, current_value: int) -> int:
        new_value: int = int(format(current_value, 'o'))
        return current_value if new_value > Microwave.MAX_VALUE else new_value


class BackspaceButton(Button):
    def __repr__(self) -> str:
        return '[bksp]'

    @override
    def press(self, current_value: int) -> int:
        if current_value < 10:
            return 0
        return int(str(current_value)[:-1])


class Microwave:
    MAX_VALUE: int = 9999
    MAX_BUTTON_PRESSES: int = 20  # guessing a few more than twice number of buttons in input.txt
    buttons: list[Button]
    results: dict[int, list[Button]]
    known_answer: int
    answer: int

    def __init__(self) -> None:
        self.buttons = []
        self.results = {}
        self.known_answer = 0
        self.answer = 0
        self._results_lock = threading.Lock()

    def __repr__(self) -> str:
        return (f'Microwave(buttons={" ".join(str(b) for b in self.buttons)}'
                f', MAX_BUTTON_PRESSES={self.MAX_BUTTON_PRESSES}, #results={len(self.results)}, answer={self.answer}'
                f', known_answer={self.known_answer})')

    def dump_buttons(self, log_level: logging._Level) -> None:
        logging.log(log_level, f'Buttons:')
        for button in self.buttons:
            logging.log(log_level, f'  {button}')

    def dump_results(self, log_level: logging._Level) -> None:
        logging.log(log_level, f'Results:')
        for result, buttons in sorted(self.results.items()):
            logging.log(log_level, f'  {result}: {" ".join(str(b) for b in buttons)}')

    def log_results(self) -> None:
        logging.info(f'Microwave results: {self}')
        if self.known_answer != 0:
            if self.answer == self.known_answer:
                logging.info(f'+++ Found correct answer: {self.answer} == {self.known_answer}')
            else:
                logging.error(f'*!* Incorrect answer found: {self.answer} != {self.known_answer}')

    def add_result(self, result: int, buttons: list[Button]) -> None:
        with self._results_lock:
            if result not in self.results:
                logging.debug(f'  new result #{len(self.results)+1} is {result}: {buttons}')
                self.results[result] = buttons

    def press_button(self, current_value: int, pressed: list[Button], button: Button) -> None:
        buttons: list[Button] = [*pressed, button]

        @functools.cache
        def compute(current_value: int, button: Button) -> int:
            result: int = button.press(current_value)
            self.add_result(result, buttons)
            if result != current_value and len(buttons) < self.MAX_BUTTON_PRESSES:
                return self.try_every_button(result, buttons)

        compute(current_value, button)

    def try_every_button(self, current_value: int, pressed: list[Button]) -> None:
        for button in self.buttons:
            self.press_button(current_value, pressed, button)

    def run(self) -> None:
        if len(self.buttons) < 1:
            raise ValueError(f'No buttons to run: {self}')
        logging.debug(f'Running on {self}')
        self.dump_buttons(logging.DEBUG)

        self.results = {}
        self.answer = 0
        with ThreadPoolExecutor() as pool:
            futures = [pool.submit(self.press_button, 0, [], b) for b in self.buttons]
        for future in futures:
            future.result()  # re-raise any exception from a worker
        if len(self.results) == 0:
            raise ValueError(f'No valid answers found: {self}')
        self.answer = sum(self.results.keys())

        self.dump_results(logging.INFO)
        self.log_results()


def main() -> int:
    args = parse_args()
    logging.basicConfig(format='%(asctime)s %(levelname)-7s: %(message)s',
                        level=logging.DEBUG if args.debug else logging.INFO)
    logging.info(f'Starting {sys.argv[0]} to read {args.input_file}...')
    logging.debug(f'{args=}')

    microwave: Microwave | None = None

    answer_pattern = re.compile(r'^\s*;\s*answer\s*=\s*(\d+)\s*(\(\w+\))?\s*$')
    button_pattern = re.compile(r'(\[[^]]+\])')
    with args.input_file.open(encoding='utf-8') as in_file:
        for line in in_file:
            if not line.strip():
                continue

            if microwave is None:
                microwave = Microwave()

            if answer_match := answer_pattern.match(line):
                known_answer: int = int(answer_match.group(1))
                logging.info(f'Found {known_answer=}')
                microwave.known_answer = known_answer
                continue

            if button_matches := button_pattern.findall(line):
                for button_str in button_matches:
                    microwave.buttons.append(Button.from_string(button_str))
            else:
                raise ValueError(f'Invalid line found in input file: {line}')

    microwave.run()
    logging.info('Completed successfully')
    return 0


if __name__ == '__main__':
    sys.exit(main())
