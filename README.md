# Fuxi Linux Private Full Backup

This private repository stores recovery instructions and integrity records. Full
backups are encrypted Release assets, not Git objects. The public source project
continues at https://github.com/ilovecnxx/xiaomi13-fuxi-linux-ubuntu26.10-kernel7.3.

## Snapshot 2026-11-14

Release tag: `backup-20261114`. A draft release is incomplete; use the published
release only after its manifest and verification record are present.

The snapshot covers the complete `/home/user/fuxi-linux` collection:

- `recovery-originals.tar.zst`: root README and directories `01-project-tree`,
  `03-build-artifacts`, `04-phone-device`, `05-nvme-recovered`, `06-docs`, `07-tools`.
- `main-workspace.tar.zst`: the full `02-github-source` directory, including `.git`,
  ignored work/build directories, private SSH material, device rollback packages,
  logs and generated artifacts. The base source revision is recorded in SNAPSHOT.md.
- `final-main.bundle`: the public Git history through the final closeout commit,
  supplied separately to apply documentation changes made after the full snapshot.

The two archives preserve file modes, symbolic links, hard links, sparse files,
ACLs and extended attributes as available to the user creating the snapshot.
They are compressed with zstd, encrypted with GnuPG AES256 and divided into 512 MiB
parts. No directories in the recovery collection are excluded. External host
applications, container storage and the live phone root filesystem are outside
this collection; the phone's pre-upgrade rollback backup is included.

## Key Custody

The random passphrase is deliberately absent from GitHub and from both archives.
It is held in a mode-600 file at:

- Host: `/home/user/fuxi-closeout-archives-20261114/backup-passphrase.txt`
- Phone: `/var/backups/fuxi-host-closeout-20261114/backup-passphrase.txt`

Keep either copy to recover the encrypted assets. Losing both makes the GitHub
archives unrecoverable. Do not commit or upload the passphrase to this repository.
The phone directory is accessible only to root. The local staging directory is
accessible only to its owner. SHA256 detects corruption; the encryption also
protects the private recovery contents.

## Restore Into an Empty Directory

Requires authenticated `gh`, GnuPG, zstd, GNU tar and Git. Download the completed
release, obtain the passphrase file separately, then verify before extracting:

```bash
gh release download backup-20261114 --repo ilovecnxx/fuxi-linux-full-backup --dir assets
cd assets
sha256sum -c SHA256SUMS
set -o pipefail
cat recovery-originals.tar.zst.gpg.part-* | gpg --batch --pinentry-mode loopback --passphrase-file /secure/backup-passphrase.txt --output recovery-originals.tar.zst --decrypt
cat main-workspace.tar.zst.gpg.part-* | gpg --batch --pinentry-mode loopback --passphrase-file /secure/backup-passphrase.txt --output main-workspace.tar.zst --decrypt
sha256sum -c PLAINTEXT-SHA256SUMS
zstd -t recovery-originals.tar.zst main-workspace.tar.zst
mkdir ../restored-fuxi-linux
chmod 700 ../restored-fuxi-linux
tar --acls --xattrs --sparse -I zstd -xf recovery-originals.tar.zst -C ../restored-fuxi-linux
tar --acls --xattrs --sparse -I zstd -xf main-workspace.tar.zst -C ../restored-fuxi-linux
git -C ../restored-fuxi-linux/02-github-source bundle verify "$PWD/final-main.bundle"
git -C ../restored-fuxi-linux/02-github-source fetch "$PWD/final-main.bundle" main
git -C ../restored-fuxi-linux/02-github-source merge --ff-only FETCH_HEAD
```

Do not extract over a live checkout or install recovered packages automatically.
Filesystems without Unix permissions or xattrs cannot preserve every property.
The public repository excludes firmware, images, private keys and raw device logs.
This private backup is not permission to redistribute those materials.

## Other Copies

The host retains the original collection and staged archives. The phone stores
separately verified archive copies on its Linux partition. The host SATA disk
labelled BACKUP encountered write timeouts during an earlier interrupted rsync;
its partial directory is not a verified backup and is not used as recovery proof.
