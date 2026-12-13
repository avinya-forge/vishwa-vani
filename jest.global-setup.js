// BUG-002 / BUG-088: tests must never write the shipped database (data/private/vedic-lake.db).
// Copy it once per run to a temp file and point lib/server-lake.ts at the copy.
const fs = require('fs');
const os = require('os');
const path = require('path');

module.exports = async () => {
  const src = path.join(__dirname, 'data', 'private', 'vedic-lake.db');
  const dst = path.join(os.tmpdir(), `vv-test-lake-${process.pid}.db`);
  if (fs.existsSync(src)) fs.copyFileSync(src, dst);
  process.env.VEDIC_LAKE_PATH = dst;
};
