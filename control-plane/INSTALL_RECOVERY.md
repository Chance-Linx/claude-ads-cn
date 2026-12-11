# Interrupted installation recovery

An installer returns the previous install to its original paths when an
installation step fails. A forced process termination or a failure during
rollback can leave `.claude-ads-install-transaction` under the configured
skill root. The installers and uninstallers refuse to touch the installation
while that directory exists.

After the installer and its children have stopped, inspect the transaction
directory. If it contains `committed`, the new install was published and the
directory contains only cleanup data. Otherwise retain a copy of the
transaction before recovery, and process the records from last to first
in Bash's tab-separated `undo` or PowerShell's `undo.jsonl`. Check each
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
