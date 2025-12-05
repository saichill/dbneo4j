from attack_graph import AttackGraph
from config import *

ag = AttackGraph(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)

for qfile in sorted(os.listdir("cypher")):
    if qfile.endswith(".cql"):
        print("\n--- Running", qfile, "---")
        query = open("cypher/" + qfile).read()
        out = ag.run(query)
        print(out)
