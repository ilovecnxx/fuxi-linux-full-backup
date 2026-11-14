# Snapshot 2026-11-14

Collection: `/home/user/fuxi-linux`, all seven top-level directories plus README.
Public source base: `d972e0147b0fb6463256a6fa514d95e6416f4fa0`.
The collection was quiescent during each archive operation. Both tar commands
exited 0. Post-creation `tar --compare --acls --xattrs` exited 0 for each archive,
comparing archive contents against the original files before subsequent closeout
documentation updates. A final Git bundle supplements those later updates.

| Archive | Compressed bytes | Uncompressed tar bytes |
|---|---:|---:|
| recovery-originals.tar.zst | 7238982239 | 16488069120 |
| main-workspace.tar.zst | 1717643193 | 8453120000 |

Both zstd integrity tests passed on the host. Both encrypted files were decrypted
locally and their resulting SHA256 matched the original compressed archives.
SHA256 and zstd integrity tests also passed for the independent copies on the
phone, followed by filesystem flush. The phone has approximately 66 GiB free after
the copies. Its backup directory is root-only and the separate passphrase is mode
600. The host staging directory is owner-only.

The private GitHub Release is still uploading. Until final server-side digest
verification and publication, it must not be treated as a complete cloud backup.

Public Maintenance Checks run 43578576371 succeeded on the base commit. The local
strict suite passed 349 script tests, 62 SuperTerm tests and 33 DSH runtime tests.
The phone runs deb9 with deb8 fallback and fuxi-device 0.20261114.1701, with successful
post-upgrade Linux reboot, automatic boot confirmation and zero health failures.
These observations do not resolve the known camera, call-audio, fast-charging and
other hardware feature gaps documented in the public TASKS.md.
