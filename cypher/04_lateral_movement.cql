MATCH path = (a:Pod)-[rels*1..12]->(b:Pod)
WHERE a <> b AND ANY(r IN rels WHERE type(r) IN [
"POD_EXEC","POD_ATTACH","SHARE_PS_NAMESPACE","CONTAINER_ATTACH"])
RETURN a, b, rels, path;
