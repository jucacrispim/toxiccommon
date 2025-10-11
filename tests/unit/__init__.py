# -*- coding: utf-8 -*-

import asyncio
import atexit

from toxiccommon.coordination import ToxicZKClient  # noqa: F402


loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)


def clean():
    if ToxicZKClient._zk_client:
        try:
            loop.run_until_complete(ToxicZKClient._zk_client.close())
        except Exception:
            pass


atexit.register(clean)
