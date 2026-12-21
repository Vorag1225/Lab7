FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir pdm
COPY pyproject.toml README.md pdm.lock ./
COPY src ./src
RUN pdm install --prod
ENTRYPOINT ["pdm","run","python","-m","user_backend"]
