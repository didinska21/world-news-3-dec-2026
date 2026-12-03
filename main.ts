import { mkdir, readFile, writeFile } from "node:fs/promises";

const LIMIT = 1_048_576;
const bundled = new URL("./entry.png", import.meta.url);
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const outputFile = `${outputDir}/entry.png`;

const image = await readFile(bundled);
if (image.byteLength > LIMIT) {
  throw new Error(`Bundled PNG is ${image.byteLength} bytes; the limit is ${LIMIT}.`);
}

const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
if (!image.subarray(0, signature.length).equals(signature)) {
  throw new Error("Bundled entry.png does not have a valid PNG signature.");
}

if (
  image.length < 33 ||
  image.readUInt32BE(8) !== 13 ||
  image.toString("ascii", 12, 16) !== "IHDR"
) {
  throw new Error("Bundled entry.png is missing its PNG IHDR chunk.");
}

const width = image.readUInt32BE(16);
const height = image.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`Bundled PNG is ${width}x${height}; expected exactly 1024x1024.`);
}

await mkdir(outputDir, { recursive: true });
await writeFile(outputFile, image);
