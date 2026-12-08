# 1. Gunakan image Python resmi yang ringan (slim)
FROM python:3.11-slim

# 2. Mencegah Python membuat file .pyc & memperlancar log terminal
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Tentukan folder kerja di dalam container
WORKDIR /code

# 4. Salin dan instal library lebih dulu (agar proses build berikutnya cepat berkat cache)
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# 5. Salin seluruh kode aplikasi ke dalam container
COPY ./app /code/app

# 6. Jalankan Uvicorn saat container menyala
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]