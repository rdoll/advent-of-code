#!/usr/bin/env python3

import argparse
import logging
import pathlib
import re
import sys
from typing import Final


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     description='Advent of Code 2026 Day 04 Part 1 Solution')

    parser.add_argument('-d', '--debug', action='store_true', help='show debug logs')
    parser.add_argument('input_file', metavar='input-file', nargs='?', type=pathlib.Path,
                        default=pathlib.Path('input.txt'), help='input file')

    args = parser.parse_args()
    return args


class BarcodeSegments:
    WILD_CHAR: Final[str] = '?'
    segment_size: int
    segments: list[str]

    def __init__(self, barcode: str, segment_size: int) -> None:
        if len(barcode) < 1 or len(barcode) > 16:
            raise ValueError(f'Invalid empty barcode: {barcode}')
        if segment_size < 1 or segment_size > len(barcode):
            raise ValueError(f'Invalid segment size: {segment_size}')
        self.segment_size = segment_size
        self.segments = self._build_segments(barcode, segment_size)

    def __repr__(self) -> str:
        return (f'BarcodeSegments(segment_size={self.segment_size}, segments={self.segments})')

    def _build_segments(self, barcode: str, segment_size: int) -> list[str]:
        segments: list[str]= [barcode[i:i + segment_size] for i in range(0, len(barcode), segment_size)]
        if len(segments[-1]) < segment_size:
            segments[-1] = segments[-1].ljust(segment_size, self.WILD_CHAR)
        return segments

    def _non_wild_in_position(self, position: int) -> set[str]:
        non_wild_chars: set[str] = set()
        for segment in self.segments:
            if segment[position] != self.WILD_CHAR:
                non_wild_chars.add(segment[position])
        return non_wild_chars

    def find_min_pattern(self) -> str | None:
        logging.debug(f'Finding min pattern in {self}')
        pattern: str = ''
        for position in range(self.segment_size):
            non_wild_chars = self._non_wild_in_position(position)
            if len(non_wild_chars) == 0:
                pattern += "r"  # default to "r" for can be truly any color
            elif len(non_wild_chars) == 1:
                pattern += non_wild_chars.pop()
            else:
                logging.debug(f'  found no valid pattern at {position=} with {non_wild_chars=}')
                return None
        return pattern


class Barcode:
    barcode: str | None
    answer: str | None
    known_answer_length: int
    known_answer_pattern: str | None

    def __init__(self) -> None:
        self.barcode = None
        self.answer = None
        self.known_answer_length = 0
        self.known_answer_pattern = None

    def __repr__(self) -> str:
        return (f'Barcode(barcode={self.barcode}, answer={self.answer}, known_answer_length={self.known_answer_length}'
                f', known_answer_pattern={self.known_answer_pattern})')

    def log_results(self) -> None:
        logging.info(f'Barcode results: {self}')
        if self.known_answer_length != 0:
            if len(self.answer) == self.known_answer_length:
                if self.answer == self.known_answer_pattern:
                    logging.info(f'+++ Found correct answer and pattern:'
                                 f' {len(self.answer)} == {self.known_answer_length}'
                                 f' {self.answer} == {self.known_answer_pattern} +++')
                else:
                    logging.info(f'-=- Found correct answer, but wrong pattern: '
                                 f' {len(self.answer)} == {self.known_answer_length} '
                                 f' {self.answer} != {self.known_answer_pattern} -=-')
            else:
                logging.error(f'*!* Incorrect answer found:'
                              f' {len(self.answer)} != {self.known_answer_length}'
                              f' {self.answer} =?= {self.known_answer_pattern} *!*')

    def run(self) -> None:
        if len(self.barcode) < 1:
            raise ValueError(f'No barcode to run: {self}')

        self.answer = None
        for segment_size in range(1, len(self.barcode) + 1):
            barcode_segments = BarcodeSegments(self.barcode, segment_size)
            min_pattern = barcode_segments.find_min_pattern()
            if min_pattern is not None:
                self.answer = min_pattern
                break

        if self.answer is None:
            raise ValueError(f'No valid pattern found: {self}')
        self.log_results()


def main() -> int:
    args = parse_args()
    logging.basicConfig(format='%(asctime)s %(levelname)-7s: %(message)s',
                        level=logging.DEBUG if args.debug else logging.INFO)
    logging.info(f'Starting {sys.argv[0]} to read {args.input_file}...')
    logging.debug(f'{args=}')

    barcode: Barcode | None = None
    total_min_pattern_length: int = 0

    answer_pattern = re.compile(r'^\s*;\s*answer\s*=\s*(\d+)\s*(\(\w+\))?\s*$')
    barcode_pattern = re.compile(r'^\s*([?roygbv]+)\s*$')
    with args.input_file.open(encoding='utf-8') as in_file:
        for line in in_file:
            if not line.strip():
                continue

            if barcode is None:
                barcode = Barcode()

            if answer_match := answer_pattern.match(line):
                known_answer_length: int = int(answer_match.group(1))
                known_answer_pattern: str | None = answer_match.group(2)
                logging.info(f'Found {known_answer_length=}, {known_answer_pattern=}')
                barcode.known_answer_length = known_answer_length
                barcode.known_answer_pattern = known_answer_pattern
                continue

            if barcode_match := barcode_pattern.match(line):
                barcode.barcode = barcode_match.group(1)
                barcode.run()
                total_min_pattern_length += len(barcode.answer)
            else:
                raise ValueError(f'Invalid line found in input file: {line}')

    logging.info(f'Total minimum pattern length: {total_min_pattern_length}')
    logging.info('Completed successfully')
    return 0


if __name__ == '__main__':
    sys.exit(main())
