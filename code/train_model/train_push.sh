python3 code.py
oras push --annotation "version=v1,event=coecys" --insecure localhost:5000/coecys/model:$1 scores.model scores.csv scores_processed.csv