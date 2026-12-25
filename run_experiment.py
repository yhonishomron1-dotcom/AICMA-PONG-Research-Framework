"""Run matched-seed experiments and export results."""
import csv
from collections import defaultdict
from statistics import mean
from pathlib import Path
from engine import experiment

if __name__=='__main__':
    rows=experiment()
    path=Path('results.csv')
    with path.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    grouped=defaultdict(list)
    for row in rows: grouped[row['model']].append(row)
    print('Synthetic experiment; modeled latency is NOT wall-clock performance')
    for model,items in sorted(grouped.items()):
        print(model,'precision',round(mean(x['precision'] for x in items),3),
              'recall',round(mean(x['recall'] for x in items),3),
              'modeled latency',round(mean(x['modeled_latency'] for x in items),5),
              'wall seconds',round(mean(x['wall_seconds'] for x in items),6))
    print('Wrote',path)
