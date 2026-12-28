// Where newer photos belong (the database still says "New uploads"). Keys are album names; ids are the first 8
// characters of the photo id; picks = magazine pages, cover first; tags = who (s/f/b) + time (d/e) for the filter.
const SCENES={
"Sidra · Car selfies":{"tags":"sd","ids":["b285116d","368be227","1c613e05","84658b28","2c224911"],"picks":["368be227","1c613e05","2c224911"]},
"Sidra · At the mirrors":{"tags":"sd","ids":["db85220b","929d9140","47d639b9","af7c88e2"],"picks":["929d9140","db85220b","47d639b9"]},
"Sidra · Entrance hallway":{"tags":"sd","ids":["5cc62e7d","cf6ef1b1","830aed65","cf0b8d4a","10d44b7f","f072f091"],"picks":["cf6ef1b1","cf0b8d4a","830aed65"]},
"Sidra · Garden walkway":{"tags":"sd","ids":["37e73272","841f872e","fc6b0ef0","1546a9fb","e5d0df08","998d0d85","ac1c3cb2","45f44607","9c23d068","840190a8","60243bfb","d3ef9669","bd96beac","ac48c97a","1cdee85b","10753790","8098b07b","0a87d0e2","a53569eb","8ac3b07b","aa7daeed"],"picks":["d3ef9669","ac48c97a","1546a9fb","e5d0df08","a53569eb","841f872e"]},
"Sidra · At the backdrop":{"tags":"sd","ids":["4f3c5b3d","87cca40d","ad507dbe","f02679ca","11cb0d3d","4fa4711b","d4d3fe2b","30b8ace9","88d4b71f","34d112cf","0b358568","be7f9207","02a20c16","dfe9749a","95de6a31","b29c3959","d5c60e47","78bfdf48","2bd36c33","b38df695","9dd4f08c","d21e7c86","b9dc3605","61fe6088","40915fd6","73914d31","496f2543","adbb74f8","a9213f08","c2d9ca3d","646fc879","c32e6db8","934bea6d","33845a99","c324641e","d75ed723","c125edd3","1fa49ac5","04066e9d","7b169adb","b0becd5f","e7d1e8c8"],"picks":["ad507dbe","f02679ca","4fa4711b","88d4b71f","02a20c16","b29c3959","d5c60e47","2bd36c33","9dd4f08c","d21e7c86"]},
"Table & food":{"tags":"se","ids":["be175fba","64fb9e7d","537dbdb8","5736973b","84232f45","b4312f67","8b8c1fb4","25f14cbb","a5b3a312","212ea8d4"],"picks":["64fb9e7d","537dbdb8","5736973b","84232f45","b4312f67","8b8c1fb4","25f14cbb","a5b3a312","212ea8d4"]},
"Venue & garden":{"tags":"fd","ids":["890315ac","276728c1","214edf5b"],"picks":["890315ac","276728c1","214edf5b"]}
};
// Order of the sections in the album and on the magazine shelf; anything not listed goes last.
const ORDER=["New uploads","Sidra · Car selfies","Sidra · Entrance hallway","Sidra · At the mirrors","Sidra · Garden walkway","Sidra · At the backdrop","Sidra · Garden portraits","Sidra · Night portraits","Group photos (day)","Table & food","Night with friends","Photo booth"];
// Magazine pages for the older albums, cover first (checked for closed eyes, blur and look-alike repeats).
const PICKS={"Group photos (day)":["9d573470"],"Night with friends":["a342a3ab"],"Photo booth":["0d2e571f","795e5f8a","f12384ab"],"Sidra · At the backdrop":["ad4541a9","0340aae3","941a7825"],"Sidra · Garden portraits":["04996294","2aeeff69","073ead7e","c73aab28","629a2cfb","3e663861","37e6524d","7c211158"],"Sidra · Night portraits":["93281102","61195459","78f04a7d","16354862","363b0278"],"Table & food":["4ecdea1c","cc9c1860","eb0c0f51"]};
// The featured magazine: best portraits, cover first.
const STORY=["04996294","368be227","d3ef9669","cf6ef1b1","929d9140","ac48c97a","1c613e05","1546a9fb","ad4541a9","0340aae3","2aeeff69","629a2cfb","93281102","78f04a7d","16354862","841f872e"];
// Test uploads and other pictures that should not be shown (they stay in storage).
const HIDDEN=["fe13e235", "9425030b"];
const rank=n=>{const i=ORDER.indexOf(n);return i<0?ORDER.length:i};
const place=list=>{for(let i=list.length;i--;)if(HIDDEN.includes(String(list[i].id).slice(0,8)))list.splice(i,1);list.forEach(p=>{const id=String(p.id).slice(0,8);for(const n in SCENES)if(SCENES[n].ids.includes(id))p.album=n});list.sort((a,b)=>rank(a.album)-rank(b.album))};
