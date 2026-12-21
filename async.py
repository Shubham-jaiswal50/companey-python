import asyncio

async def fetch_data():
    # 'await' yields control while waiting for the network/database response
    await asyncio.sleep(2) 
    return "Data fetched successfully!"

async def main():
    result = await fetch_data()
    print(result)

# Runs the asynchronous loop
asyncio.run(main())