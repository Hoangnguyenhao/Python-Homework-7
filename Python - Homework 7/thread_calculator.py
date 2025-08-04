import asyncio
from concurrent.futures import ThreadPoolExecutor

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

async def run_in_thread(executor, func, *args):
    loop = asyncio.get_running_loop()
    result = await loop.run_in_executor(executor, func, *args)
    return result

async def main():
    a = 10
    b = 5

    with ThreadPoolExecutor(max_workers=4) as executor:
        tasks = [
            run_in_thread(executor, add, a, b),
            run_in_thread(executor, subtract, a, b),
            run_in_thread(executor, multiply, a, b),
            run_in_thread(executor, divide, a, b),
        ]
        results = await asyncio.gather(*tasks)

        print(f"Addition result: {results[0]}")
        print(f"Subtraction result: {results[1]}")
        print(f"Multiplication result: {results[2]}")
        print(f"Division result: {results[3]}")

if __name__ == "__main__":
    asyncio.run(main())
