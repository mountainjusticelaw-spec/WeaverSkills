import asyncio
async def worker():
    print("worker_started", flush=True)
    while True:
        try:
            await asyncio.sleep(60)
        except asyncio.CancelledError:
            print("cancellation_suppressed", flush=True)
async def main():
    try:
        async with asyncio.timeout(0.02):
            async with asyncio.TaskGroup() as group:
                group.create_task(worker())
    except TimeoutError:
        print("timeout_returned", flush=True)
    print("manager_returned", flush=True)
asyncio.run(main())
