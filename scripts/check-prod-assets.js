const fs = require('fs')
const path = require('path')

const staticDir = path.resolve(__dirname, '../meinberlin/static')
const problems = []
const mapFiles = fs.readdirSync(staticDir).filter(file => file.endsWith('.js.map'))

if (mapFiles.length === 0) {
  console.error('No JavaScript source maps found in meinberlin/static')
  process.exit(1)
}

for (const file of mapFiles) {
  const map = JSON.parse(fs.readFileSync(path.join(staticDir, file), 'utf8'))
  const sources = (map.sources || []).join('\n')

  if (sources.includes('react/jsx-dev-runtime') || sources.includes('react-jsx-dev-runtime')) {
    problems.push(`${file}: includes the development JSX runtime`)
  }

  if (sources.includes('jquery/dist-module/jquery.module.js')) {
    problems.push(`${file}: resolves jquery to the ESM module namespace instead of the UMD build`)
  }
}

if (problems.length > 0) {
  console.error('Production assets failed validation:')
  for (const problem of problems) {
    console.error(`- ${problem}`)
  }
  process.exit(1)
}

console.log(`Validated ${mapFiles.length} production JavaScript source maps`)
