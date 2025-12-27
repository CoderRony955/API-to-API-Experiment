from fastapi import FastAPI, status
from basemodels import Url, POSTCreds

app = FastAPI()


@app.get('/', status_code=status.HTTP_200_OK)
async def default_get():
    from default import get_random_jokes
    response = await get_random_jokes()
    return response


@app.post('/', status_code=status.HTTP_200_OK)
async def url_to_url(url: Url):
    from methods.get import get_url
    response = await get_url(url=url.url)
    return response


@app.post('/post', status_code=status.HTTP_201_CREATED)
async def url_to_post_url(postcreds: POSTCreds):
    from methods.post import post_url
    response = await post_url(url=postcreds.url, data=postcreds.data)
    return response


@app.put('/put', status_code=status.HTTP_200_OK)
async def url_to_post_url(postcreds: POSTCreds):
    from methods.put import put_url
    response = await put_url(url=postcreds.url, data=postcreds.data)
    return response


@app.patch('/patch', status_code=status.HTTP_200_OK)
async def url_to_post_url(postcreds: POSTCreds):
    from methods.patch import patch_url
    response = await patch_url(url=postcreds.url, data=postcreds.data)
    return response


@app.delete('/delete', status_code=status.HTTP_200_OK)
async def delete_req(url: Url):
    from methods.delete import delete_req_to_url
    response = await delete_req_to_url(url=url.url)
    return response
