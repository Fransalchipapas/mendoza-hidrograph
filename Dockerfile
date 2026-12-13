FROM python:3.12-slim

WORKDIR /app


COPY uv.lock .

RUN pip install uv

RUN uv sync --frozen


EXPOSE 8000

CMD ["uv, run, gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]

