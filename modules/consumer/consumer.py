'''Basic consumer to ingest bluesky events'''
import logging

from atproto import (
    AsyncFirehoseSubscribeReposClient,
    CAR,
    firehose_models,
    parse_subscribe_repos_message,
)

#from stream import connect

logger = logging.getLogger(__name__)


async def on_message_handler(message: firehose_models.MessageFrame) -> None:
    '''callack to handle incoming firehose events'''
    commit = parse_subscribe_repos_message(message)
    logger.debug(commit)
    for op in commit.ops:
        if op.action == 'create':
            # likes
            # posts
            # follows
        elif op.action == 'update':
            # ignore for now
            pass
        elif op.action == 'delete':
            # ignore for now
            pass
        else:
            logger.error(f'unknown op type {op.action}')


async def consume() -> None:
    '''subscribe to the bluesky firehose and consume events'''
    client = AsyncFirehoseSubscribeReposClient()
    await client.start(on_message_handler)
