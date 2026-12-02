#!/usr/bin/env python3

import argparse
import logging
import math
import pathlib
import re
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter,
                                     description='Advent of Code 2026 Day 01 Part 2 Solution')

    parser.add_argument('-d', '--debug', action='store_true', help='show debug logs')
    parser.add_argument('input_file', metavar='input-file', nargs='?', type=pathlib.Path,
                        default=pathlib.Path('input.txt'), help='input file')

    args = parser.parse_args()
    return args


def bottom_three_ids(ids: dict[int, int]) -> list[int]:
    ids_by_count: list[(int, int)] = []
    for id, count in ids.items():
        for i, (existing_id, existing_count) in enumerate(ids_by_count):
            if count > existing_count:
                ids_by_count.insert(i, (id, count))
                break
        else:  
            ids_by_count.append((id, count))

    return [id for id, count in ids_by_count[-3:]]


def main() -> int:
    args = parse_args()
    logging.basicConfig(format='%(asctime)s %(levelname)-7s: %(message)s',
                        level=logging.DEBUG if args.debug else logging.INFO)
    logging.info(f'Starting {sys.argv[0]} to read {args.input_file}...')
    logging.debug(f'{args=}')

    known_answer: int = 0
    ids: dict[int, int] = {}

    answer_pattern = re.compile(r'^\s*;\s*answer\s*=\s*(\d+)\s*$')
    id_pattern = re.compile(r'^\s*(\d+)\s*$')
    with args.input_file.open(encoding='utf-8') as in_file:
        for line in in_file:
            if a_match := answer_pattern.match(line):
                known_answer = int(a_match.group(1))
                logging.info(f'Found {known_answer=}')
            elif i_match := id_pattern.match(line):
                id: int = int(i_match.group(1))
                if id == 0:
                    logging.warning(f'Zero ID found on {line=}')
                    continue
                if id not in ids:
                    ids[id] = 0
                ids[id] += 1
            else:
                logging.info(f'Skipping invalid {line=}')
    logging.info(f'Found {len(ids)} IDs in input file')

    bottom_three: list[int] = bottom_three_ids(ids)
    answer: int = math.prod(bottom_three)
    logging.info(f'Results: {bottom_three=}, {answer=}')
    
    if known_answer != 0:
        if answer == known_answer:
            logging.info(f'Found correct answer: {answer} == {known_answer}')
        else:
            logging.error(f'Incorrect answer found: {answer} != {known_answer}')

    logging.info('Completed successfully')
    return 0


if __name__ == '__main__':
    sys.exit(main())
