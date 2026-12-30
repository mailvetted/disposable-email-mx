// Detect disposable email addresses by their MX servers (Node 18+).
// node isDisposable.mjs someone@example.com
import { resolveMx } from "node:dns/promises";

const LIST_URL = "https://raw.githubusercontent.com/mailvetted/disposable-email-mx/main/data/disposable-email-mx.txt";

export async function loadHosts(url = LIST_URL) {
  const res = await fetch(url);
  return (await res.text()).split("\n").map((l) => l.trim()).filter(Boolean);
}

export async function isDisposable(email, hosts) {
  const domain = email.split("@").pop().trim().toLowerCase();
  const mx = await resolveMx(domain).catch(() => []);
  return mx.some(({ exchange }) => {
    const h = exchange.toLowerCase().replace(/\.$/, "");
    return hosts.some((x) => h === x || h.endsWith("." + x));
  });
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const hosts = await loadHosts();
  for (const address of process.argv.slice(2)) {
    console.log(address, (await isDisposable(address, hosts)) ? "disposable" : "not detected");
  }
}
