FROM python:3.12-slim
RUN pip install --no-cache-dir duckdb==1.5.4
COPY seed.py /seed.py
ENTRYPOINT ["python", "/seed.py"]
