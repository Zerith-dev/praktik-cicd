# Nama image dituliskan lengkap (docker.io/...) agar bisa dibuild oleh Docker maupun Podman
FROM docker.io/library/python:3.12-slim

WORKDIR /app
COPY app.py .

CMD ["python", "app.py"]
