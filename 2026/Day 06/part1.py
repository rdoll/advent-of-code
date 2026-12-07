#!/usr/bin/env python3

import abc
import argparse
import functools
import logging
import math
import pathlib
import re
import sys
from typing import override


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     description='Advent of Code 2026 Day 06 Part 1 Solution')

    parser.add_argument('-d', '--debug', action='store_true', help='show debug logs')
    parser.add_argument('input_file', metavar='input-file', nargs='?', type=pathlib.Path,
                        default=pathlib.Path('input.txt'), help='input file')

    args = parser.parse_args()
    return args


class LightConnections:
    map: dict[int, set[int]]

    def __init__(self):
        self.map = {}

    def add_connection(self, id1: int, id2: int) -> None:
        if id1 in self.map:
            self.map[id1].add(id2)
        else:
            self.map[id1] = {id2}
        if len(self.map[id1]) > 4:
            raise ValueError(f'Light {id1} cannot have more than 4 connections: {self.map[id1]}')

        if id2 in self.map:
            self.map[id2].add(id1)
        else:
            self.map[id2] = {id1}
        if len(self.map[id2]) > 4:
            raise ValueError(f'Light {id2} cannot have more than 4 connections: {self.map[id2]}')

    def __repr__(self) -> str:
        return f'LightConnections(#map={len(self.map)})'


class LightGrid:
    side_width: int
    connections: LightConnections
    results_grid: list[list[int]]
    known_answer: int
    answer: int

    def __init__(self, connections: LightConnections) -> None:
        side_width: int = int(math.sqrt(len(connections.map)))
        if side_width * side_width != len(connections.map):
            raise ValueError(f'Invalid number of connections: {connections}')
        if side_width % 2 == 0:
            raise ValueError(f'Size width must be odd to create a single center: {connections}')

        self.side_width = side_width
        self.connections = connections
        self.results_grid = []
        self.known_answer = 0
        self.answer = 0

    def __repr__(self) -> str:
        return (f'LightGrid(side_width={self.side_width}, answer={self.answer}, known_answer={self.known_answer})')

    def _validate_results_grid(self) -> None:
        if len(self.results_grid) != self.side_width:
            raise ValueError(f'Results grid does not have {self.side_width} rows: {len(self.results_grid)}')
        for row in self.results_grid:
            if len(row) != self.side_width:
                raise ValueError(f'Results grid row does not have {self.side_width} columns: {len(row)}')

    @property
    def center_light(self) -> int:
        self._validate_results_grid()
        center: int = self.side_width // 2
        return self.results_grid[center][center]

    def dump_results_grid(self, log_level: logging._Level) -> None:
        logging.log(log_level, f'Results Grid:')
        for row in self.results_grid:
            logging.log(log_level, f'  {" ".join(format("%4u", id) for id in row)}')

    def log_results(self) -> None:
        logging.info(f'LightGrid results: {self}')
        if self.known_answer != 0:
            if self.answer == self.known_answer:
                logging.info(f'+++ Found correct answer: {self.answer} == {self.known_answer}')
            else:
                logging.error(f'*!* Incorrect answer found: {self.answer} != {self.known_answer}')

    @functools.cache
    def num_possible_neighbors(self, row: int, col: int) -> int:
        neghbors: int = 0
        if row > 0:
            neghbors += 1  # can go up
        if row < self.side_width - 1:
            neghbors += 1  # can go down
        if col > 0:
            neghbors += 1  # can go left
        if col < self.side_width - 1:
            neghbors += 1  # can go right
        if neghbors < 2:
            raise ValueError(f'Number of neighbors cannot be < 2: {self.num_possible_neighbors}')
        return neghbors

    @functools.cache
    def light_could_be_placed(self, id: int, row: int, col: int) -> bool:
        if len(self.connections[id]) > self.num_possible_neighbors(row, col):
            return False
        return True

    def place_light(self, id: int, row: int, col: int, unplaced: list[int], grid: list[list[int]]) -> None:
        pass

    def try_next_light(self, row: int, col: int, unpacked: list[int], grid: list[list[int]]) -> None:
        # go thru unplaced looking for next light that can be placed
        # TBD
        pass

    def run(self) -> None:
        self.results_grid = {}
        self.answer = 0

        empty_grid: list[list[int]] = [[] for row in range(1, self.side_width + 1)]
        self.try_next_light(0, 0, self.connections.map.keys(), empty_grid)

        self.answer = self.center_light
        self.dump_results_grid(logging.INFO)
        self.log_results()


def main() -> int:
    args = parse_args()
    logging.basicConfig(format='%(asctime)s %(levelname)-7s: %(message)s',
                        level=logging.DEBUG if args.debug else logging.INFO)
    logging.info(f'Starting {sys.argv[0]} to read {args.input_file}...')
    logging.debug(f'{args=}')

    light_connections: LightConnections | None = None

    answer_pattern = re.compile(r'^\s*;\s*answer\s*=\s*(\d+)\s*(\(\w+\))?\s*$')
    connection_pattern = re.compile(r'^\s*(\d+)-([0-9,]+)\s*$')
    with args.input_file.open(encoding='utf-8') as in_file:
        for line in in_file:
            if not line.strip():
                continue

            if light_connections is None:
                light_connections = LightConnections()

            if answer_match := answer_pattern.match(line):
                known_answer: int = int(answer_match.group(1))
                logging.info(f'Found {known_answer=}')
                light_connections.known_answer = known_answer
                continue

            if light_matches := connection_pattern.match(line):
                id1: int = int(light_matches.group(1))
                for id2 in light_matches.group(2).split(','):
                    light_connections.add_connection(id1, int(id2))
            else:
                raise ValueError(f'Invalid line found in input file: {line}')

    logging.info(f'Loaded light connections {light_connections}')
    light_grid: LightGrid = LightGrid(light_connections)
    light_grid.run()
    logging.info(f'Center light is {light_grid.answer}')

    logging.info('Completed successfully')
    return 0


if __name__ == '__main__':
    sys.exit(main())
