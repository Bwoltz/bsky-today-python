import argparse
import asyncio
import logging
import pdb

from consumer import consume

logger = logging.getLogger(__name__)

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-v', '--verbose', action='store_true')
    return parser.parse_args()
    
def init_logger(verbose: bool):
    if verbose:
        log_level = logging.DEBUG
    else:
        log_level = logging.INFO

    logging.basicConfig(level=log_level)

def main():
    args = parse_args()
    init_logger(args.verbose)

    try:
        asyncio.run(consume())
    except KeyboardInterrupt:
        logging.info('Exiting...')

if __name__ == '__main__':
    main()
