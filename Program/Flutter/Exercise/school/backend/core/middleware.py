import http
import json
import time

from fastapi import Request
from fastapi.responses import JSONResponse

import core.lib as lib
from api.app_setting.models import TBL_APP_SETTING
from api.system_setting.models import TBL_SYSTEM_SETTING
from core.logger import logger

from .db import db


async def log_request_middleware(request: Request, call_next):
    """
    Middleware to log all requests: method, path, query params, request body, and response body.
    Skip logging for Swagger UI related requests and file upload endpoint.
    """
    # Skip logging for Swagger UI related requests
    if request.url.path.startswith('/docs') or request.url.path.startswith('/openapi.json') or request.url.path.startswith('/redoc') or request.url.path == '/api/v1/wb/upload-file':
        return await call_next(request)

    url = f"{request.url.path}?{request.query_params}" if request.query_params else request.url.path
    start_time = time.time()
    # Read request body safely
    body_bytes = await request.body()
    try:
        body_str = body_bytes.decode('utf-8')
        # Try to format JSON body with indentation
        try:
            body_json = json.loads(body_str)
            body_str = json.dumps(body_json, indent=2)
        except:
            pass
    except Exception:
        body_str = str(body_bytes)
    # Recreate the request stream for downstream handlers
    async def receive():
        return {"type": "http.request", "body": body_bytes}
    request._receive = receive

    # Intercept the response body
    from starlette.responses import StreamingResponse
    response = await call_next(request)

    response_body = b""
    async for chunk in response.body_iterator:
        response_body += chunk
    # Log the request and response details
    try:
        response_str = response_body.decode('utf-8')
        # Try to format JSON response with indentation
        try:
            response_json = json.loads(response_str)
            response_str = json.dumps(response_json, indent=2)
        except:
            pass
    except Exception:
        response_str = str(response_body)
    logger.debug("==================== START LOGGER ====================")
    logger.info(f"[REQUEST]    : {request.method} {request.url.path} | Query: {dict(request.query_params)} | Body: {body_str}")
    logger.info(f"[RESPONSE]   : {request.method} {request.url.path} | Status: {response.status_code}")
    # Rebuild the response with the buffered body
    new_response = StreamingResponse(iter([response_body]), status_code=response.status_code, headers=dict(response.headers), media_type=response.media_type)
    process_time = (time.time() - start_time) * 1000
    formatted_process_time = "{0:.2f}".format(process_time)
    host = getattr(getattr(request, "client", None), "host", None)
    port = getattr(getattr(request, "client", None), "port", None)
    try:
        status_phrase = http.HTTPStatus(response.status_code).phrase
    except ValueError:
        status_phrase = ""
        print(f"Unknown status code: {response.status_code}")
    logger.info(f'[{host}:{port}] - "{request.method} {url}" {response.status_code} {status_phrase} {formatted_process_time}ms')
    logger.debug("==================== END LOGGER ====================\n")
    return new_response

def check_app_is_offline(request):
    is_offline = False 

    if request.url.path.startswith('/v1/m/'):
        obj = db.query(TBL_APP_SETTING).first()
        if obj and obj.app_online == False:
            is_offline = True

    return is_offline

def check_system_is_offline(request):
    is_offline = False 
    if request.url.path.startswith('/v1/wb/'):
        obj = db.query(TBL_SYSTEM_SETTING).first()
        if obj and obj.system_online == False:
            is_offline = True

    return is_offline

def offline_response():
    return JSONResponse({
                "ok": False,
                "status": 400,
                "title": "System Offline",
                "message": "System is Offline, please contact administrator for more information",
                "error": {},
                "data": {
                    "post": [],
                    "meta_data": {}
                },
                "redirct_url": "",
                "request_id": ""
            }, status_code = 400 )