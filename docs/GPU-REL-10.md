# GPU-REL-10 · GPU driver release policy

Revision 1.0 · Graphics validation · [Engineering document in Google Drive](https://docs.google.com/document/d/1msS6-B5nnzV-M7agcd6PU8NrSAxaWHbzsgyWmPR4LwA/edit)

## When can a driver ship?

The dashboard may show Ready to release only when every required test ID has exactly one PASS result for the build. This validation profile requires ten tests. A missing, duplicate, failed, skipped or unrecognized required result blocks release.

## How to handle a skipped test

Check the required test list before interpreting the lab result. An optional skip has no effect. A required skip means the lab has no evidence of a pass. Preserve the recorded result and route the test back to its lab owner.

PM-010 · Sleep and resume is required. If the test bench is unavailable, GPU Lab 04 must rerun it against the same build and publish a fresh report before release.

## What the reviewer needs

Include the original decision, the corrected decision and evidence that both used identical input. Show the regression failing on the original code and passing on the patch. Verify that an all-pass run stays eligible and an optional skip stays nonblocking.

An engineer reviews the dashboard change. Only lab evidence can clear the driver release hold.
