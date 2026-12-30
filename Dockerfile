FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY product_management/ ./product_management/

CMD [ "python", "-m", "product_management.main" ]