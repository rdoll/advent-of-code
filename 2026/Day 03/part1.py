#!/usr/bin/env python3

import argparse
import logging
import pathlib
import re
import sys
from typing import Final


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     description='Advent of Code 2026 Day 03 Part 1 Solution')

    parser.add_argument('-d', '--debug', action='store_true', help='show debug logs')
    parser.add_argument('input_file', metavar='input-file', nargs='?', type=pathlib.Path,
                        default=pathlib.Path('input.txt'), help='input file')

    args = parser.parse_args()
    return args


class TreeMap:
    TREE_CHAR: Final[str] = '#'
    GROUND_CHAR: Final[str] = '.'
    grid: list[list[str]]
    squares: int
    known_answer: int

    def __init__(self) -> None:
        self.grid = []
        self.squares = 0
        self.known_answer = 0

    @property
    def width(self) -> int:
        if len(self.grid) < 1:
            raise ValueError('No rows in grid')
        return len(self.grid[0])

    @property
    def height(self) -> int:
        if len(self.grid) < 1:
            raise ValueError('No rows in grid')
        return len(self.grid)

    def __repr__(self) -> str:
        return (f'TreeMap(width={self.width}, height={self.height}, squares={self.squares}'
                f', known_answer={self.known_answer})')

    def add_row(self, row: str) -> None:
        if not row or len(row) < 1:
            raise ValueError(f'Invalid empty row: {row}')
        if any(c not in (self.TREE_CHAR, self.GROUND_CHAR) for c in row):
            raise ValueError(f'Invalid char in row: {row}')
        if len(self.grid) > 0 and len(row) != self.width:
            raise ValueError(f'Row length mismatch: {row}')
        self.grid.append(list(row))

    def dump_rows(self, log_level: logging._Level) -> None:
        for row in self.grid:
            logging.log(log_level, ''.join(row))

    def check_square(self, r1: int, c1: int, r2: int, c2: int) -> bool:
        if r1 < 0 or r1 >= r2:
            raise ValueError(f'Invalid r1 coordinate: {r1}')
        if c1 < 0 or c1 >= c2:
            raise ValueError(f'Invalid c1 coordinate: {c1}')
        if r2 > self.height - 1:
            raise ValueError(f'Invalid r2 coordinate: {r2}')
        if c2 > self.width - 1:
            raise ValueError(f'Invalid c2 coordinate: {c2}')

        result: bool = (self.grid[r1][c1] == self.TREE_CHAR
                and self.grid[r1][c2] == self.TREE_CHAR
                and self.grid[r2][c1] == self.TREE_CHAR
                and self.grid[r2][c2] == self.TREE_CHAR)
        #logging.debug(f'Checking square from ({r1}, {c1}) to ({r2}, {c2}) is {result}')
        return result

    def find_squares(self) -> int:
        logging.debug(f'Finding squares in {self}')
        self.dump_rows(logging.DEBUG)
        self.squares = 0
        for r1 in range(self.height - 1):
            for c1 in range(self.width - 1):
                for r2 in range(r1 + 1, self.height):
                    for c2 in range(c1 + 1, self.width):
                        if r2 - r1 == c2 - c1 and self.check_square(r1, c1, r2, c2):
                            self.squares += 1
                            logging.debug(f'  found square {self.squares} at ({r1}, {c1}) to ({r2}, {c2})')
        return self.squares

    def log_results(self) -> None:
        logging.info(f'TreeMap results: {self}')
        if self.known_answer != 0:
            if self.squares == self.known_answer:
                logging.info(f'+++ Found correct answer: {self.squares} == {self.known_answer} +++')
            else:
                logging.error(f'*!* Incorrect answer found: {self.squares} != {self.known_answer} *!*')

    def run(self) -> None:
        if len(self.grid) < 2:
            raise ValueError(f'Not enough rows in grid to find squares: {self}')
        self.find_squares()
        self.log_results()


def main() -> int:
    args = parse_args()
    logging.basicConfig(format='%(asctime)s %(levelname)-7s: %(message)s',
                        level=logging.DEBUG if args.debug else logging.INFO)
    logging.info(f'Starting {sys.argv[0]} to read {args.input_file}...')
    logging.debug(f'{args=}')

    tree_map: TreeMap | None = None

    answer_pattern = re.compile(r'^\s*;\s*answer\s*=\s*(\d+)\s*$')
    tree_pattern = re.compile(r'^\s*([.#]+)\s*$')
    with args.input_file.open(encoding='utf-8') as in_file:
        for line in in_file:
            if not line.strip():
                if tree_map is not None:
                    tree_map.run()
                    tree_map = None
                continue

            if tree_map is None:
                tree_map = TreeMap()

            if answer_match := answer_pattern.match(line):
                known_answer = int(answer_match.group(1))
                logging.info(f'Found {known_answer=}')
                tree_map.known_answer = known_answer
                continue

            if tree_match := tree_pattern.match(line):
                tree_map.add_row(tree_match.group(1))
            else:
                raise ValueError(f'Invalid line found in input file: {line}')

    if tree_map is not None:
        tree_map.run()

    logging.info('Completed successfully')
    return 0


if __name__ == '__main__':
    sys.exit(main())
