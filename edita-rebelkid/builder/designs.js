// Beats = the client's own sentences (word indices into WORDS, edit time).
// Each beat has 3 designs (A/B/C) built only from components measured in the reference (spec/STYLE.md).
// Layer kinds: cap (small caption pages), tier (serif line + big accent line), stack (big words, one per line),
// typed (Step label + serif typed), tilt (two rotated words), stk (sticker: cork | note), card (full screen: polka | plaid | burst | swirl).
// cam: in | out | punch | still     fx: leak, bw
window.FIX = {0:'I',12:"I'm",24:'f*ck',32:"I'm",39:"I'm",43:'50-step',44:'',55:"I'm",61:"I've",73:"I'm",80:'Marshall',83:"I'm",88:"I'm",90:"I'm",
  94:"McDonald's",104:"McDonald's",105:"I'm",110:'a*s',111:'Diet',112:'Coke',114:'I',116:'Selling',117:'Sunset',123:"Victoria's",124:'Secret',145:"I'm"};
window.BEATS = [
 {a:0,b:10,name:'Hook', d:[
  {n:'Small caps → "to / a / man" stack',cam:'in',L:[{k:'cap',a:0,b:7},{k:'stack',a:8,b:10,acc:[10]}]},
  {n:'Two-tier: serif line + pink "to a man"',cam:'punch',L:[{k:'cap',a:0,b:2},{k:'tier',s:[3,7],g:[8,10]}]},
  {n:'Small caps → caps accent TO A MAN',cam:'out',L:[{k:'cap',a:0,b:7},{k:'tier',s:null,g:[8,10],caps:1}]}]},
 {a:11,b:16,name:'Getting in the shower', d:[
  {n:'Two-tier "getting in my / shower"',cam:'out',L:[{k:'cap',a:11,b:12},{k:'tier',s:[13,15],g:[16,16]}]},
  {n:'Stack "in / my / shower"',cam:'in',L:[{k:'cap',a:11,b:13},{k:'stack',a:14,b:16,acc:[16]}]},
  {n:'Clean small captions + punch',cam:'punch',L:[{k:'cap',a:11,b:16}]}]},
 {a:17,b:24,name:'Hot as f*ck', d:[
  {n:'Stack "be / hot / as / f*ck"',cam:'in',L:[{k:'cap',a:17,b:20},{k:'stack',a:21,b:24,acc:[22],red:[24]}]},
  {n:'Caps accent HOT AS F*CK',cam:'punch',L:[{k:'cap',a:17,b:21},{k:'tier',s:null,g:[22,24],caps:1}]},
  {n:'B&W punch + red "f*ck"',cam:'punch',fx:['bw'],L:[{k:'cap',a:17,b:21},{k:'stack',a:22,b:24,red:[24]}]}]},
 {a:25,b:30,name:'Burn my body', d:[
  {n:'"It\'s almost" serif + pink "burn"',cam:'out',L:[{k:'tier',s:[25,27],g:[28,28]},{k:'cap',a:29,b:30}]},
  {n:'Stack "gonna / burn / my / body"',cam:'in',L:[{k:'cap',a:25,b:26},{k:'stack',a:27,b:30,red:[28]}]},
  {n:'Tilted words "burn" "body"',cam:'out',L:[{k:'cap',a:25,b:27},{k:'tilt',w:[28,30]}]}]},
 {a:31,b:38,name:'Step out of the shower', d:[
  {n:'Light leak → "Step 1:" typed serif',cam:'in',fx:['leak'],L:[{k:'typed',a:31,b:38,label:'Step 1:'}]},
  {n:'Small captions + punch',cam:'punch',L:[{k:'cap',a:31,b:38}]},
  {n:'Card: polka typewriter sheet',cam:'still',L:[{k:'card',type:'polka',a:31,b:38}]}]},
 {a:39,b:46,name:'50-step skincare', d:[
  {n:'Card: plaid with scalloped tags',cam:'still',L:[{k:'cap',a:39,b:42},{k:'card',type:'plaid',a:43,b:46}]},
  {n:'Caps accent 50-STEP',cam:'punch',L:[{k:'cap',a:39,b:42},{k:'tier',s:null,g:[43,44],caps:1},{k:'cap',a:45,b:46}]},
  {n:'Stack "50-step / skincare / routine"',cam:'in',L:[{k:'cap',a:39,b:42},{k:'stack',a:43,b:46,acc:[43]}]}]},
 {a:47,b:54,name:'On my face', d:[
  {n:'Captions → stack "my / face"',cam:'out',L:[{k:'cap',a:47,b:52},{k:'stack',a:53,b:54,acc:[54]}]},
  {n:'Corkboard sticker "on my face"',cam:'in',L:[{k:'cap',a:47,b:51},{k:'stk',type:'cork',a:52,b:54}]},
  {n:'B&W punch + captions',cam:'punch',fx:['bw'],L:[{k:'cap',a:47,b:54}]}]},
 {a:55,b:60,name:'Moisturize', d:[
  {n:'Two-tier "I\'m gonna / moisturize"',cam:'in',L:[{k:'tier',s:[55,56],g:[57,57]},{k:'cap',a:58,b:60}]},
  {n:'Stack "moisturize / my / entire / body"',cam:'out',L:[{k:'cap',a:55,b:56},{k:'stack',a:57,b:60,acc:[60]}]},
  {n:'Card: starburst + corkboard',cam:'still',L:[{k:'card',type:'burst',a:55,b:60}]}]},
 {a:61,b:64,name:'Lit a candle', d:[
  {n:'Two-tier "I\'ve lit a / candle"',cam:'out',L:[{k:'tier',s:[61,63],g:[64,64]}]},
  {n:'Stack "lit / a / candle"',cam:'in',L:[{k:'cap',a:61,b:61},{k:'stack',a:62,b:64,acc:[64]}]},
  {n:'Paper note sticker',cam:'punch',L:[{k:'cap',a:61,b:62},{k:'stk',type:'note',a:63,b:64}]}]},
 {a:65,b:72,name:'Smells heavenly', d:[
  {n:'One huge pink word "heavenly"',cam:'in',L:[{k:'cap',a:65,b:66},{k:'stack',a:67,b:67,acc:[67]},{k:'cap',a:68,b:72}]},
  {n:'Two-tier "it smells / heavenly"',cam:'out',L:[{k:'tier',s:[65,66],g:[67,67]},{k:'cap',a:68,b:72}]},
  {n:'Light leak → typed serif line',cam:'in',fx:['leak'],L:[{k:'typed',a:65,b:72,label:''}]}]},
 {a:73,b:86,name:'Marshall speaker', d:[
  {n:'Two-tier "Marshall speaker"',cam:'out',L:[{k:'cap',a:73,b:78},{k:'tier',s:[79,79],g:[80,81]},{k:'cap',a:82,b:86}]},
  {n:'Card: pink swirl, big words',cam:'in',L:[{k:'cap',a:73,b:76},{k:'card',type:'swirl',a:77,b:81},{k:'cap',a:82,b:86}]},
  {n:'Tilted "Marshall" "speaker"',cam:'punch',L:[{k:'cap',a:73,b:79},{k:'tilt',w:[80,81]},{k:'cap',a:82,b:86}]}]},
 {a:87,b:94,name:"McDonald's", d:[
  {n:"Caps accent McDONALD'S (red)",cam:'in',L:[{k:'cap',a:87,b:93},{k:'tier',s:null,g:[94,94],caps:1,col:'red'}]},
  {n:"Stack \"have / some / McDonald's\"",cam:'out',L:[{k:'cap',a:87,b:91},{k:'stack',a:92,b:94,acc:[94]}]},
  {n:'Light leak → "Step 2:" typed',cam:'in',fx:['leak'],L:[{k:'typed',a:87,b:94,label:'Step 2:'}]}]},
 {a:95,b:100,name:'Waiting outside', d:[
  {n:'Small captions + punch',cam:'punch',L:[{k:'cap',a:95,b:100}]},
  {n:'Two-tier "already waiting / outside my door"',cam:'out',L:[{k:'tier',s:[95,97],g:[98,100]}]},
  {n:'Paper note "outside my door"',cam:'in',L:[{k:'cap',a:95,b:97},{k:'stk',type:'note',a:98,b:100}]}]},
 {a:101,b:112,name:'Diet Coke', d:[
  {n:'Stack "fat / a*s / Diet / Coke"',cam:'out',L:[{k:'cap',a:101,b:108},{k:'stack',a:109,b:112,acc:[111,112]}]},
  {n:'Card: plaid tags',cam:'still',L:[{k:'cap',a:101,b:103},{k:'card',type:'plaid',a:104,b:112,pick:[[104,104],[109,110],[111,112]]}]},
  {n:'Two-tier "a fat a*s / Diet Coke"',cam:'punch',L:[{k:'cap',a:101,b:107},{k:'tier',s:[108,110],g:[111,112]}]}]},
 {a:113,b:117,name:'Selling Sunset', d:[
  {n:'Two-tier "while I watch / Selling Sunset"',cam:'in',L:[{k:'tier',s:[113,115],g:[116,117]}]},
  {n:'Tilted "Selling" "Sunset"',cam:'out',L:[{k:'cap',a:113,b:115},{k:'tilt',w:[116,117]}]},
  {n:'Card: pink swirl "Selling Sunset"',cam:'still',L:[{k:'cap',a:113,b:115},{k:'card',type:'swirl',a:116,b:117}]}]},
 {a:118,b:125,name:'Pajamas', d:[
  {n:'Serif "Victoria\'s Secret" + pink "pajamas"',cam:'out',L:[{k:'cap',a:118,b:122},{k:'tier',s:[123,124],g:[125,125]}]},
  {n:'Stack "little / Victoria\'s / Secret / pajamas"',cam:'in',L:[{k:'cap',a:118,b:121},{k:'stack',a:122,b:125,acc:[125]}]},
  {n:'Card: polka typewriter sheet',cam:'still',L:[{k:'card',type:'polka',a:118,b:125}]}]},
 {a:126,b:130,name:'How do you explain', d:[
  {n:'Stack "how / do / you / explain / this"',cam:'in',L:[{k:'stack',a:126,b:130,acc:[129]}]},
  {n:'B&W punch + captions',cam:'punch',fx:['bw'],L:[{k:'cap',a:126,b:130}]},
  {n:'Two-tier "how do you / explain this"',cam:'out',L:[{k:'tier',s:[126,128],g:[129,130]}]}]},
 {a:131,b:136,name:'Suck being a man', d:[
  {n:'Stack "suck / being / a / man" (red)',cam:'out',L:[{k:'cap',a:131,b:132},{k:'stack',a:133,b:136,red:[136]}]},
  {n:'Two-tier "it would / suck"',cam:'in',L:[{k:'tier',s:[131,132],g:[133,133]},{k:'cap',a:134,b:136}]},
  {n:'B&W punch + stack',cam:'punch',fx:['bw'],L:[{k:'cap',a:131,b:132},{k:'stack',a:133,b:136,acc:[133]}]}]},
 {a:137,b:142,name:'Life is worth living', d:[
  {n:'Light leak → two-tier "worth living"',cam:'in',fx:['leak'],L:[{k:'tier',s:[137,138],g:[139,140]},{k:'cap',a:141,b:142}]},
  {n:'Stack "life / is / worth / living"',cam:'out',L:[{k:'stack',a:137,b:140,acc:[140]},{k:'cap',a:141,b:142}]},
  {n:'Light leak → "Step 3:" typed',cam:'in',fx:['leak'],L:[{k:'typed',a:137,b:142,label:'Step 3:'}]}]},
 {a:143,b:149,name:'So happy (end)', d:[
  {n:'Stack "so / happy / right / now"',cam:'in',L:[{k:'cap',a:143,b:145},{k:'stack',a:146,b:149,acc:[147]}]},
  {n:'Card: starburst + corkboard (end card)',cam:'still',L:[{k:'cap',a:143,b:145},{k:'card',type:'burst',a:146,b:149}]},
  {n:'Corkboard sticker "so happy"',cam:'out',L:[{k:'cap',a:143,b:145},{k:'stk',type:'cork',a:146,b:147},{k:'cap',a:148,b:149}]}]}
];
