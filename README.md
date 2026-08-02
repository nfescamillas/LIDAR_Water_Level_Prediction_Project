
uv python list
uv python pin 3.9
uv init
uv pip list
uv add pycaret 
uv add scikit-learn
uv add matplotlib seaborn
uv run python -m ipykernel install --user --name=pycaret-env --display-name "Python (pycaret-env)"
uv run jupyter notebook
uv add fastapi uvicorn 
uv add --dev requests
uv run uvicorn predict:app --host 0.0.0.0 --port 9696 --reload


