from attack_graph import AttackGraph
from config import *

ag = AttackGraph(NEO4J_URI, NEO4J_USER, NEO3_PASSWORD)

print("Universal Paths:", ag.universal_attack_paths())
print("Privilege Escalation:", ag.privilege_escalation())
print("Container Escape:", ag.container_escape())
print("Lateral Movement:", ag.lateral_movement())
