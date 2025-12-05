MATCH path = (p:Pod)-[rels*1..10]->(i:Identity)
WHERE ANY(r IN rels WHERE type(r) IN ["TOKEN_STEAL","IDENTITY_ASSUME","PERMISSION_DISCOVER"])
RETURN p, i, rels, path;
