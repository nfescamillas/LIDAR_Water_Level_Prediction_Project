FROM python:3.9

RUN pip install uv

WORKDIR /app

COPY ".python-version" "pyproject.toml" "uv.lock" ./
RUN uv sync --locked

COPY "predict.py" "model.pkl" ./

EXPOSE 9696

ENTRYPOINT ["uv", "run","uvicorn", "predict:app", "--host", "0.0.0.0", "--port", "9696"]