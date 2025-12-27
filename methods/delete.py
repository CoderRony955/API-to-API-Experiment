import httpx


async def delete_req_to_url(url: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.delete(url=url)
            if response.status_code != 200:
                return {"status": response.status_code}

            return response.text
    except Exception as e:
        return {"error": e}
