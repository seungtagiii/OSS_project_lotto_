# 1. 강의자료 기준 파이썬 베이스 이미지 지정
FROM python:3.10

# 2. 컨테이너 내부 환경 변수 설정 (파이썬 버퍼링 제거)
ENV PYTHONUNBUFFERED=1

# 3. 컨테이너 내 작업 디렉토리 폴더 지정
WORKDIR /app

# 4. 소스코드 및 요구 패키지 복사
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/

# 5. 컨테이너 가동 시 장고 웹 서버 자동 구동 명령
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]