FROM python:3.14

WORKDIR /code

COPY requirements.txt /code

RUN pip install -r requirements.txt --no-cache-dir --upgrade

COPY main.py /code

ENTRYPOINT [ "uvicorn" ]
CMD [ "main:app", "--host", "0.0.0.0" ]