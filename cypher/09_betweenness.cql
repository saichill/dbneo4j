CALL gds.betweenness.stream({
nodeProjection:"*",
relationshipProjection:"*"})
YIELD nodeId, score
RETURN gds.util.asNode(nodeId).id AS node, score
ORDER BY score DESC LIMIT 15;
