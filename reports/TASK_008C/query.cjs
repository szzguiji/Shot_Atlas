const fs=require('fs'),engine=require('./engine.js')(require('./base.json'),require('./cards.json'),fs.readFileSync('routes.txt','utf8'),require('./search.js').rankLibrary)
module.exports=engine.find
if(require.main===module)console.log(JSON.stringify(engine.find(process.argv.slice(2).join(' ')),null,2))
