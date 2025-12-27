import httpx


async def get_random_jokes():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url="https://official-joke-api.appspot.com/jokes/random")
            if response.status_code != 200:
                return {"status": response.status_code}

            return response.text
    except Exception as e:
        return {"error": e}
