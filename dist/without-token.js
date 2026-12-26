// Windows replacement for `env -u OP_SERVICE_ACCOUNT_TOKEN <command>`: op run starts this
// helper, which removes the token and runs the command with the terminal attached.
import { spawn } from "node:child_process";
const [command, ...args] = process.argv.slice(2);
if (command === undefined)
    process.exit(2);
const env = { ...process.env };
delete env.OP_SERVICE_ACCOUNT_TOKEN;
const child = spawn(command, args, { env, stdio: "inherit" });
child.on("error", () => process.exit(1));
child.on("exit", (code, signal) => process.exit(signal === null ? (code ?? 1) : 1));
