'''Basic consumer to ingest bluesky events'''
import logging

from atproto import FirehoseSubscribeReposClient, firehose_models

#from stream import connect

logger = logging.getLogger(__name__)


async def on_message_handler(message: firehose_models.MessageFrame) -> None:
    '''callack to handle incoming firehose events'''
    logger.debug(message.data)

async def consume():
    '''subscribe to the bluesky firehose and consume events'''
    client = FirehoseSubscribeReposClient()
    await client.start(on_message_handler)
