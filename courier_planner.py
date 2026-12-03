import argparse, csv, heapq, random, time
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    destination: str
    priority: int
    deadline: int
    weight: int
    value: int

def load_parcels(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader=csv.DictReader(f)
        required={"parcel_id","destination","priority","deadline","weight","value"}
        if not required.issubset(reader.fieldnames or []): raise ValueError("CSV is missing required columns")
        items=[]
        for r in reader:
            p=Parcel(r["parcel_id"].strip(),r["destination"].strip(),int(r["priority"]),int(r["deadline"]),int(r["weight"]),int(r["value"]))
            if not p.parcel_id or not p.destination or min(p.priority,p.deadline,p.weight,p.value)<0: raise ValueError("Invalid parcel row: "+str(r))
            items.append(p)
    if not items: raise ValueError("Parcel dataset is empty")
    return items

def insertion_sort(items):
    a=list(items)
    for i in range(1,len(a)):
        x=a[i]; j=i-1
        while j>=0 and (-a[j].priority,a[j].deadline)>(-x.priority,x.deadline):
            a[j+1]=a[j]; j-=1
        a[j+1]=x
    return a

def knapsack(items, capacity):
    if capacity<0: raise ValueError("Capacity cannot be negative")
    dp=[0]*(capacity+1); take=[[False]*(capacity+1) for _ in items]
    for i,p in enumerate(items):
        for c in range(capacity,p.weight-1,-1):
            candidate=dp[c-p.weight]+p.value
            if candidate>dp[c]: dp[c]=candidate; take[i][c]=True
    chosen=[]; c=capacity
    for i in range(len(items)-1,-1,-1):
        if take[i][c]: chosen.append(items[i]); c-=items[i].weight
    return list(reversed(chosen)),dp[capacity]

def build_graph(edges):
    g={}
    for a,b,w in edges:
        if w<0: raise ValueError("Dijkstra requires non-negative edge weights")
        g.setdefault(a,{})[b]=w; g.setdefault(b,{})[a]=w
    return g

def dijkstra(graph,start):
    if start not in graph: raise ValueError("Unknown start: "+start)
    dist={v:float("inf") for v in graph}; prev={v:None for v in graph}
    dist[start]=0; queue=[(0,start)]
    while queue:
        d,u=heapq.heappop(queue)
        if d!=dist[u]: continue
        for v,w in graph[u].items():
            nd=d+w
            if nd<dist[v]: dist[v]=nd; prev[v]=u; heapq.heappush(queue,(nd,v))
    return dist,prev

def reconstruct_path(previous,destination):
    if destination not in previous: raise ValueError("Unknown destination: "+destination)
    path=[]; node=destination
    while node is not None: path.append(node); node=previous[node]
    return list(reversed(path))

def nearest_neighbour_tour(graph,start):
    if start not in graph: raise ValueError("Unknown start: "+start)
    remaining=set(graph)-{start}; route=[start]; total=0; current=start
    while remaining:
        choices=[(w,v) for v,w in graph[current].items() if v in remaining]
        if not choices: break
        w,nxt=min(choices); total+=w; route.append(nxt); remaining.remove(nxt); current=nxt
    if start in graph[current]: total+=graph[current][start]; route.append(start)
    return route,total

def insertion_sort_numbers(values):
    a=list(values)
    for i in range(1,len(a)):
        x=a[i]; j=i-1
        while j>=0 and a[j]>x: a[j+1]=a[j]; j-=1
        a[j+1]=x
    return a

def benchmark(sizes=(100,500,1000),seed=7):
    rng=random.Random(seed); results=[]
    for n in sizes:
        values=[rng.randrange(1000000) for _ in range(n)]
        parcels=[Parcel(str(i),"Stop"+str(i),rng.randrange(1,6),rng.randrange(1,10),rng.randrange(1,11),rng.randrange(10,200)) for i in range(n)]
        t=time.perf_counter(); insertion_sort_numbers(values); sort_time=time.perf_counter()-t
        t=time.perf_counter(); knapsack(parcels,100); pack_time=time.perf_counter()-t
        graph_size=min(n,100)
        edges=[("N"+str(i),"N"+str((i+1)%graph_size),rng.randrange(1,20)) for i in range(graph_size)]
        graph=build_graph(edges)
        t=time.perf_counter(); dijkstra(graph,"N0"); path_time=time.perf_counter()-t
        t=time.perf_counter(); nearest_neighbour_tour(graph,"N0"); tour_time=time.perf_counter()-t
        results.append((n,sort_time,pack_time,path_time,tour_time))
    return results

EDGES=[("Hub","North",4),("Hub","East",6),("Hub","South",7),("North","East",2),("North","West",5),("East","South",3),("East","West",4),("South","West",2),("South","Central",5),("West","Central",3),("Central","Airport",4),("South","Airport",8),("Airport","Hub",12)]

def run(data,capacity):
    parcels=load_parcels(data); graph=build_graph(EDGES)
    print("\nCOURIER ROUTE & PACKAGE OPTIMIZATION SYSTEM\n"+"="*48)
    print(f"Parcels: {len(parcels)} | Vehicle capacity: {capacity} kg")
    print("\n1. PRIORITIZED PARCELS")
    for p in insertion_sort(parcels): print(f"{p.parcel_id}: {p.destination}, priority={p.priority}, deadline={p.deadline}")
    chosen,value=knapsack(parcels,capacity)
    print("\n2. 0/1 KNAPSACK SELECTION")
    print("Selected:",", ".join(p.parcel_id for p in chosen) or "None")
    print(f"Weight: {sum(p.weight for p in chosen)} kg | Value: {value}")
    dist,prev=dijkstra(graph,"Hub")
    print("\n3. DIJKSTRA SHORTEST PATHS")
    for place in sorted(graph): print(f"{place}: {dist[place]:.0f} km | "+" -> ".join(reconstruct_path(prev,place)))
    route,length=nearest_neighbour_tour(graph,"Hub")
    print("\n4. NEAREST-NEIGHBOUR DELIVERY TOUR")
    print(" -> ".join(route)); print("Tour distance:",length,"km")
    print("\n5. RUNTIME COMPARISON")
    print(f"{'n':>6} {'Sort (s)':>12} {'Knapsack (s)':>14} {'Dijkstra (s)':>14} {'TSP approx (s)':>16}")
    for n,a,b,c,d in benchmark(): print(f"{n:>6} {a:>12.6f} {b:>14.6f} {c:>14.6f} {d:>16.6f}")
    print("\nExecution completed.")

def main():
    parser=argparse.ArgumentParser(description="Courier planning capstone")
    parser.add_argument("--data",default="data/parcels.csv")
    parser.add_argument("--capacity",type=int,default=15)
    args=parser.parse_args()
    try: run(args.data,args.capacity)
    except (OSError,ValueError) as e: parser.error(str(e))

if __name__=="__main__": main()
