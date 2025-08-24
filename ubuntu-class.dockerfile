FROM ubuntu:24.04

RUN apt-get update &&\
    apt-get install -y python3 python3-pip &&\
    rm -rf /var/lib/apt/lists/*

RUN mkdir -p /app

COPY Class.py ./app/

CMD ["python3" , "/app/Class.py"]
