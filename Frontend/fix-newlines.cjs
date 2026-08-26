const fs = require('fs');
const path = require('path');

const srcDir = path.join('c:/projects/AutoPostIn/Frontend', 'src');
const targets = [
  path.join(srcDir, 'pages'),
  path.join(srcDir, 'components'),
  path.join(srcDir, 'layouts')
];

function walk(dir) {
  let results = [];
  const list = fs.readdirSync(dir);
  list.forEach(file => {
    file = path.join(dir, file);
    const stat = fs.statSync(file);
    if (stat && stat.isDirectory()) {
      results = results.concat(walk(file));
    } else if (file.endsWith('.tsx')) {
      results.push(file);
    }
  });
  return results;
}

let filesToUpdate = [];
targets.forEach(t => {
  if (fs.existsSync(t)) {
    filesToUpdate = filesToUpdate.concat(walk(t));
  }
});

filesToUpdate.forEach(file => {
  let content = fs.readFileSync(file, 'utf8');
  // Replace literal '\n' characters with actual newlines
  content = content.replace(/\\n/g, '\n');
  fs.writeFileSync(file, content);
});

console.log('Fixed literal newlines in all files.');
