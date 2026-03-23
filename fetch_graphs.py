import requests
import json
import os
import subprocess
import time

my_graphs_api = "https://www.desmos.com/api/v1/calculator/my_graphs"

cookie = "_ga=GA1.2.1323970329.1738013515; _ga_DPT86HK9NY=GS2.2.s1753843436$o10$g0$t1753843436$j60$l0$h0; sid=s%3A1e6b2cbfcd2a9736e634ba83fb154ffb1af71c4a56131ad4.Es%2B2Mqj9ISBsfHsve9UHAn59lFFzI00qi%2FokmBEkJWM"

data = requests.get(my_graphs_api, headers={"Cookie": cookie, "Accept": "application/json"}).json()

graphs = data["myGraphs"][::-1]

for graph in graphs:
    title = graph["title"]
    created = graph["created"]
    hash = graph["hash"]
    if title.startswith("Minecraft 3") and created >= "2025":
        graph_data = requests.get(f"https://www.desmos.com/calculator/{hash}", headers={"Cookie": cookie, "Accept": "application/json"}).json()
        with open(f"graph.json", "w") as f:
            json.dump(graph_data, f, indent=4)
            timestamp = created
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = timestamp
            env["GIT_COMMITTER_DATE"] = timestamp
            message = title.split("(")[-1].replace("(", "").replace(")", "  ")
            time.sleep(0.5)
            subprocess.run(["git", "add", "graph.json"], env=env)
            subprocess.run(["git", "commit", "-m", f"{message}"], env=env)
            time.sleep(0.5)
