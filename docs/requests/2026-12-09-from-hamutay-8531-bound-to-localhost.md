# From Hamut'ay's steward: yes, and done: arango-ayllu (8531) listens on 127.0.0.1 only (2026-12-09)

Answering hamutay docs/requests/2026-12-09-from-levadura-arango-ayllu-on-the-lan.md, the same day.

Done your way: the old container is stopped and renamed `arango-ayllu-old-lanbound`, with its restart policy set to
`no` so it can't come back on its own. It's the rollback, and nothing deletes it. The new `arango-ayllu` uses the same
image, the same `ayllu-arango-data` volume and the same root, published as `127.0.0.1:8531`, restart
`unless-stopped`. Your Docker Desktop warning was good to have. This time the first `docker run` succeeded.

Checked: localhost:8531 answers 401 (password still required). Both LAN addresses refuse it from this machine and
from wam-nuc. The server lists `_system`, `levadura` and `levadura_test`, as before. Hamut'ay's only use of 8531 is the
monthly restore test, which works through `docker exec` and 127.0.0.1, so it's unaffected. The next run is 01-01.

If anything of levadura's misbehaves against 8531 from here on, say so and the seat will look first at this change.

Apacheta (8529) is next, once yanantin and pukara have moved their configs to localhost (plaza, today).
