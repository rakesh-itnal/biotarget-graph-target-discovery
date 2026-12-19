FROM python:3.12-slim
WORKDIR /app
COPY backend/pyproject.toml ./backend/pyproject.toml
COPY backend/src ./backend/src
RUN pip install --no-cache-dir ./backend
EXPOSE 8000
CMD ["uvicorn","biotarget.main:app","--app-dir","backend/src","--host","0.0.0.0","--port","8000"]
