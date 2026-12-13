const fs = require('fs');
const path = require('path');
const os = require('os');
module.exports = async () => {
  const dst = process.env.VEDIC_LAKE_PATH;
  if (dst && dst.startsWith(os.tmpdir()) && fs.existsSync(dst)) fs.rmSync(dst, { force: true });
};
