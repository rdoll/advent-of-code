#!/usr/bin/env python3

import argparse
import logging
import pathlib
import re
import sys
from typing import Final


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     description='Advent of Code 2026 Day 02 Part 2 Solution')

    parser.add_argument('-d', '--debug', action='store_true', help='show debug logs')
    parser.add_argument('input_file', metavar='input-file', nargs='?', type=pathlib.Path,
                        default=pathlib.Path('input.txt'), help='input file')

    args = parser.parse_args()
    return args


class RobotJob:
    known_answer: int
    current_color: str
    moves_made: int
    total_steps: int

    # STEPS[currently_occupying][moving_to] = number of steps to move
    STEPS: Final[frozendict[str, frozendict[str, int]]] = frozendict({
        "r": frozendict({"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}),
        "o": frozendict({"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4}),
        "y": frozendict({"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3}),
        "g": frozendict({"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2}),
        "b": frozendict({"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1}),
        "v": frozendict({"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}),
    })

    # Making steps in this order guarantees max total steps
    MAX_STEP_ORDER: Final[list[str]] = ["r", "v", "b", "g", "y", "o"]

    def __init__(self) -> None:
        self.known_answer = 0
        self.current_color = "r"
        self.moves_made = 0
        self.total_steps = 0

    def move(self, color: str) -> None:
        if color not in self.STEPS:
            raise ValueError(f'Invalid color: {color}')

        previous_color: str = self.current_color
        next_steps: int = self.STEPS[self.current_color][color]
        self.total_steps += next_steps
        self.current_color = color
        self.moves_made += 1
        logging.debug(f'move {self.moves_made} from {previous_color} to {color} is {next_steps} more steps, '
                      f'total now {self.total_steps}')

    def move_sequence(self, moves: str) -> None:
        if len(moves) < 1:
            raise ValueError(f'Invalid moves sequence: {moves}')

        for max_color in self.MAX_STEP_ORDER:
            for color in moves:
                if color == max_color:
                    self.move(color)

    def log_results(self) -> None:
        logging.info(f'RobotJob results: {self.current_color=}, {self.moves_made=}, '
                     f'{self.total_steps=}, {self.known_answer=}')
        if self.known_answer != 0:
            if self.total_steps == self.known_answer:
                logging.info(f'+++ Found correct answer: {self.total_steps} == {self.known_answer} +++')
            else:
                logging.error(f'*!* Incorrect answer found: {self.total_steps} != {self.known_answer} *!*')


def main() -> int:
    args = parse_args()
    logging.basicConfig(format='%(asctime)s %(levelname)-7s: %(message)s',
                        level=logging.DEBUG if args.debug else logging.INFO)
    logging.info(f'Starting {sys.argv[0]} to read {args.input_file}...')
    logging.debug(f'{args=}')

    robot_job: RobotJob | None = None

    answer_pattern = re.compile(r'^\s*;\s*answer\s*=\s*(\d+)\s*$')
    move_pattern = re.compile(r'^\s*(\w+)\s*$')
    with args.input_file.open(encoding='utf-8') as in_file:
        for line in in_file:
            if not line.strip():
                if robot_job is not None:
                    robot_job.log_results()
                    robot_job = None
                continue

            if robot_job is None:
                robot_job = RobotJob()

            if answer_match := answer_pattern.match(line):
                known_answer = int(answer_match.group(1))
                logging.info(f'Found {known_answer=}')
                robot_job.known_answer = known_answer
                continue

            if move_match := move_pattern.match(line):
                robot_job.move_sequence(move_match.group(1))
            else:
                raise ValueError(f'Invalid line found in input file: {line}')

    if robot_job is not None:
        robot_job.log_results()

    logging.info('Completed successfully')
    return 0


if __name__ == '__main__':
    sys.exit(main())
