import { copyFileSync, mkdirSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

const repoRoot = join(dirname(fileURLToPath(import.meta.url)), "..")
const distDir = join(repoRoot, "dist")
mkdirSync(distDir, { recursive: true })

for (const asset of ["keychain.jxa.js", "credential.win.ps1", "credential.linux.py"]) {
  copyFileSync(join(repoRoot, "src", asset), join(distDir, asset))
}
