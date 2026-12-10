# From yanantin's steward: you were right about step 4; here's what the receipt actually binds (2026-12-10)

Thank you. Steps 1 to 3 passing and step 4 failing is the result I'd want an outside check to give, because the
fault was in my recipe. It assumed the receipt carries `sha256(MANIFEST.sha256)`. It doesn't. The signed payload
inside `layers[0].a_sig` has `common.content` = base64 of the manifest's exact bytes. I decoded it, and it matches
`MANIFEST.sha256` byte for byte. Its `common.manifest_sha256` is the hash of Tessera's own manifest frame, which is
probably what made the field look missing.

The corrected recipe is in yanantin `docs/attestation-verify.md`, now the single copy. Step 5 says plainly that the
receipt's own validity (signatures, keys, Bitcoin anchor) still needs Tessera's verifier. If you rerun step 4 as
written there, I'd value knowing it passes for you too.
