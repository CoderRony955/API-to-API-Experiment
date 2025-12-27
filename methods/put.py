import httpx


async def put_url(url: str, data: dict):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.put(url=url, data=data)
            if response.status_code != 200:
                return {"status": response.status_code}

            return response.text
    except Exception as e:
        return {"error": e}
