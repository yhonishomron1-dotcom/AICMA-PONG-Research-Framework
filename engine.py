"""AICMA-PONG: deterministic synthetic graph retrieval research demonstrator."""
from dataclasses import dataclass
from collections import deque
from time import perf_counter
import random
import math

@dataclass
class Result:
    model: str
    query: int
    retrieved: int
    relevant: int
    precision: float
    recall: float
    duplicates: int
    rounds: int
    modeled_latency: float
    wall_seconds: float
    converged: bool


def make_graph(seed=42, communities=5, per_community=30):
    """Create ground-truth thematic communities; graph is synthetic, not real AI memory."""
    rng=random.Random(seed)
    n=communities*per_community
    labels={i:i//per_community for i in range(n)}
    graph={i:{} for i in range(n)}
    for i in range(n):
        for j in range(i+1,n):
            same=labels[i]==labels[j]
            if rng.random() < (0.22 if same else 0.012):
                weight=rng.uniform(0.65,1.0) if same else rng.uniform(0.05,0.35)
                graph[i][j]=graph[j][i]=weight
    return graph,labels


def run(graph, labels, query, model='D', budget=35, max_rounds=16, alpha=0.25,
        initial_latency=0.02, min_latency=0.002, expansion=4):
    """Each model receives the same unique-node budget; no model is guaranteed to win.

    A: sequential BFS, B: alternating fixed exchange, C: adaptive exchange,
    D: adaptive exchange with bounded weighted-neighbor expansion.
    Timing model is an assumption, not measured hardware acceleration.
    """
    if model not in 'ABCD': raise ValueError('model must be A, B, C or D')
    if query not in graph: raise ValueError('query absent from graph')
    if budget < 1 or max_rounds < 1 or expansion < 1: raise ValueError('positive parameters required')
    start=perf_counter()
    visited={query}; frontier=deque([query]); duplicates=0; rounds=0; latency=0.0
    useful=1; stable=0
    while frontier and len(visited)<budget and rounds<max_rounds:
        rounds+=1
        # Paddle A selects memory; Paddle B ranks associations in B/C/D.
        batch=1 if model in 'ABC' else min(expansion,len(frontier))
        selected=[frontier.popleft() for _ in range(min(batch,len(frontier)))]
        new_this_round=0
        for node in selected:
            neighbors=list(graph[node].items())
            if model in 'BCD': neighbors.sort(key=lambda pair:(-pair[1],pair[0]))
            for target,weight in neighbors:
                if target in visited:
                    duplicates+=1
                    continue
                if len(visited)>=budget: break
                visited.add(target);frontier.append(target);new_this_round+=1
                if labels[target]==labels[query]: useful+=1
        # Fixed baseline versus hypothetical adaptive processing-time model.
        if model in 'AB': latency+=initial_latency
        else: latency+=min_latency+(initial_latency-min_latency)/(1+alpha*useful)
        if new_this_round==0: stable+=1
        else: stable=0
        if stable>=3: break
    relevant=sum(labels[v]==labels[query] for v in visited)
    truth=sum(x==labels[query] for x in labels.values())
    return Result(model,query,len(visited),relevant,relevant/len(visited),relevant/truth,
                  duplicates,rounds,latency,perf_counter()-start,stable>=3)


def experiment(seeds=range(10), queries_per_seed=5, **kwargs):
    rows=[]
    for seed in seeds:
        graph,labels=make_graph(seed)
        for query in range(queries_per_seed):
            for model in 'ABCD':
                result=run(graph,labels,query,model=model,**kwargs)
                rows.append({'seed':seed,**vars(result)})
    return rows
