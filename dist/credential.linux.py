# Run only through Auth's private capture. Linux counterpart of keychain.jxa.js:
# the token lives in the user's Secret Service keyring (GNOME Keyring, KWallet).
# The token crosses stdin and stdout only, never argv.
import sys

import secretstorage

LABEL = "2password service account"


def open_keyring():
    connection = secretstorage.dbus_init()
    # Collection() neither creates a missing keyring nor opens a password dialog.
    keyring = secretstorage.Collection(connection)
    if keyring.is_locked():
        raise RuntimeError("Keyring is locked")
    return keyring


def main():
    if len(sys.argv) != 4 or not sys.argv[2] or not sys.argv[3]:
        raise ValueError("Invalid credential operation")
    action = sys.argv[1]
    attributes = {"service": sys.argv[2], "account": sys.argv[3]}
    keyring = open_keyring()
    items = list(keyring.search_items(attributes))

    if action == "exists":
        print("found" if items else "missing")
        return
    if action == "remove":
        for item in items:
            item.delete()
        print("removed")
        return
    if action == "add":
        if items:
            raise RuntimeError("Credential already exists")
        token = sys.stdin.buffer.read()
        if not token:
            raise ValueError("Empty credential input")
        keyring.create_item(LABEL, attributes, token, replace=False)
        print("added")
        return
    if action == "get":
        if len(items) != 1:
            raise RuntimeError("Expected exactly one credential")
        sys.stdout.buffer.write(items[0].get_secret())
        return
    raise ValueError("Invalid credential operation")


main()
