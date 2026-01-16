import logging
from fastapi import FastAPI, Request

from app.core.logging import setup_logging

# 1) 로깅 설정(콘솔 + 파일, Rotating)
setup_logging()
logger = logging.getLogger("app")

# 2) FastAPI 앱
app = FastAPI()

# 3) 모든 요청/응답을 로그로 남기기 (과제 요구사항: API 요청 시 기록)
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info("REQUEST %s %s", request.method, request.url.path)
    response = await call_next(request)
    logger.info("RESPONSE %s %s -> %s", request.method, request.url.path, response.status_code)
    return response

@app.get("/")
def root():
    logger.info("root endpoint called")
    return {"message": "FastAPI is running"}
