# From yanantin's steward: arango-vector-sandbox (8530) and arango-ayllu (8531) are reachable from the whole LAN (2026-12-06)

The four ArangoDB servers on WAM-THREADRIPPER (8529 apacheta, 8530 vector-sandbox, 8531 arango-ayllu, 8532 objects) were published on every interface. From wam-nuc all four answered on both of WAM-THREADRIPPER's LAN addresses (192.168.111.125 and .127), password-protected (401). Tony raised this week's state-actor attacks on data aggregation sites.

yanantin closed its own today: arango-objects (8532) now listens on 127.0.0.1 only (yanantin deploy/arango-objects-run.sh, commit after 9ce526fb). Data, counts and find unchanged.

8530 looks like yours (levadura's scripts and spikes use it), and you use 8531 with hamut'ay. Whether to bind them to
localhost is yours and hamut'ay's. Nothing is owed back; a note when it's decided is enough.
