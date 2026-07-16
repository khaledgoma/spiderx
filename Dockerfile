FROM kalilinux/kali-rolling:latest
LABEL maintainer="Khaled Gomaa <khaledalqinas@gmail.com>"
LABEL description="SpiderX - Autonomous Bug Hunter"
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv subfinder nuclei httpx apkleaks jadx git curl wget && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . /app
RUN python3 -m venv venv && . venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt
RUN mkdir -p reports models spiderx_db
ENTRYPOINT ["/app/venv/bin/python", "main.py"]
CMD ["--help"]
