CALL gds.pageRank.stream({
nodeProjection:["Pod","Container","Identity","Node","Volume","PermissionSet","Endpoint"],
relationshipProjection:"*"})
YIELD nodeId, score
RETURN gds.util.asNode(nodeId).id AS node, score
ORDER BY score DESC LIMIT 20;
