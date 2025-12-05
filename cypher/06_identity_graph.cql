MATCH path = (i:Identity)-[rels*1..5]->(p:PermissionSet)
RETURN i, p, rels, path;
