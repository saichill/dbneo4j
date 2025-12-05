from neo4j import GraphDatabase

class AttackGraph:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def run(self, query, params=None):
        with self.driver.session() as s:
            return list(s.run(query, params))

    def universal_attack_paths(self):
        q = open("cypher/01_universal_paths.cql").read()
        return self.run(q)

    def privilege_escalation(self):
        q = open("cypher/02_privilege_escalation.cql").read()
        return self.run(q)

    def container_escape(self):
        q = open("cypher/03_container_escape.cql").read()
        return self.run(q)

    def lateral_movement(self):
        q = open("cypher/04_lateral_movement.cql").read()
        return self.run(q)
