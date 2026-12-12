# Interrupted installation recovery

## Cleanup after a successful install

Both installers commit by moving the active transaction to a `committed`
directory inside a new `.claude-ads-install-cleanup.*` sibling under the
configured skill root. If a retired file cannot be removed, the installer
reports the exact cleanup path and keeps its journal. The new installation
can run, reinstall, and uninstall while the backup is still present.

Once the installer and its children have stopped, verify the new receipt and
inspect the exact reported directory. Confirm it is the installer-created
directory under your skill root and that neither it nor its `committed`
child is a symlink or reparse point. Release any open handles or restore
delete access only to the retired files, then remove that exact cleanup
directory. Remove any nested links as links without traversing their
targets. Its journal is historical and must never be replayed. Leave other
directories with similar names alone. If the reported cleanup directory is
empty, remove it as an empty directory.

## Recovery before commit

An installation failure normally restores the previous install to its
original paths. A forced termination or failed rollback can leave
`.claude-ads-install-transaction` under the skill root. Install and uninstall
stop at that active path until it is resolved.

After the installer and its children have stopped, retain a copy of the
active transaction. An older installer may have left a `committed` marker
file inside the active transaction. In that case the files are retired
backups and the journal must not be replayed. If both the marker and the
journal are missing, preserve the remaining files and verify the existing
manifest and receipt before attempting manual recovery. If you confirm the
current install was committed, move the legacy directory intact to an unused
sibling under the same skill root, then follow the cleanup steps above.

For an uncommitted transaction, process the records from last to first in
Bash's tab-separated `undo` or PowerShell's `undo.jsonl`. Check each
destination belongs to the intended skill or agent root before restoring it.

- `F` with a backup restores that file from the transaction directory.
  An `F` without a backup removes only the file created by this attempt.
- `R` with a `venv` backup restores that directory to the recorded
  `.venv` path, replacing the partial new environment. If the record
  names a backup that is absent, the old environment was never moved or was
  already restored. An `R` without a backup removes the partial
  environment created by this attempt.
- `D` removes a directory created by this attempt only if it is empty.

Run the restored `.venv` interpreter and its pip launcher at the recorded
path. When recovery is complete, remove the transaction directory to allow the
installer or uninstaller to run again.
