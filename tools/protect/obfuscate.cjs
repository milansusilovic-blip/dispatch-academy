// Protects the game code before it is packed into the iOS/Android app (or the web demo).
// Usage: node tools/protect/obfuscate.cjs <in.html> [out.html]
const fs=require('fs');const JO=require('javascript-obfuscator');
const inp=process.argv[2]||'www/index.html',out=process.argv[3]||inp;
let h=fs.readFileSync(inp,'utf8');let n=0;
h=h.replace(/<script>([\s\S]*?)<\/script>/g,(m,code)=>{
  if(code.trim().length<2000)return m;n++;
  const r=JO.obfuscate(code,{
    compact:true,target:'browser',identifierNamesGenerator:'mangled',renameGlobals:false,
    stringArray:true,stringArrayEncoding:['base64'],stringArrayThreshold:0.75,
    stringArrayRotate:true,stringArrayShuffle:true,stringArrayIndexShift:true,
    stringArrayWrappersCount:1,stringArrayWrappersType:'variable',
    splitStrings:false,controlFlowFlattening:false,deadCodeInjection:false,
    selfDefending:false,debugProtection:false,transformObjectKeys:false,
    numbersToExpressions:false,simplify:true,unicodeEscapeSequence:false,
    sourceMap:false,seed:Date.now()%100000});
  return '<script>'+r.getObfuscatedCode().replace(/<\/script/gi,'<\\/script')+'</script>'});
if(!n){console.error('no script found');process.exit(1)}
fs.writeFileSync(out,h);console.log('protected',n,'script(s):',inp,'->',out,(h.length/1e6).toFixed(2)+' MB');
