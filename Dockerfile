FROM python:3.12-alpine3.22

ENV APP_HOME=/app

RUN apk add --no-cache --virtual .build-deps \
    build-base \
    gcc \
    musl-dev \
    libffi-dev \
    python3-dev \
    unixodbc-dev \
    && apk add --no-cache libffi unixodbc \
    && addgroup -S appgroup && adduser -S appuser -G appgroup

WORKDIR $APP_HOME

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    apk del .build-deps

COPY . $APP_HOME
RUN chown -R appuser:appgroup $APP_HOME

USER appuser

EXPOSE 8080

ENV FLASK_APP=app.py

CMD ["flask", "run", "--host=0.0.0.0", "--port=8080"]