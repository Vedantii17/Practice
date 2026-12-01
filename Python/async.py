import asyncio

async def fechdata():
    print("Fetching Data...")
    await asyncio.sleep(2)
    print("Data Fetched")

asyncio.run(fechdata())