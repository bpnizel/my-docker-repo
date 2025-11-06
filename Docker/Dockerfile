From python:3.11-slim

WORKDIR /app

COPY my_access_server.py /app/
COPY config.json /app/
COPY requirements.txt /app/
COPY printColor.py /app/

RUN pip install -r requirements.txt

ENV HOST_IP = 127.0.0.1
 
EXPOSE 80

CMD ["python", "my_access_server.py"] 