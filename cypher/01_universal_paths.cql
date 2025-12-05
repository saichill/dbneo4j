MATCH path = (a)-[rels*1..10]->(b)
WHERE id(a) <> id(b)
RETURN a, b, rels, path
LIMIT 20;
