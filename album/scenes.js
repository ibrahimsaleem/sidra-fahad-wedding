// Where newer photos belong (the database still says "New uploads"). Keys are album names; ids are the first 8
// characters of the photo id; picks = magazine pages, cover first; tags = who (s/f/b) + time (d/e) for the filter.
const SCENES={
"Sidra · Car selfies":{"tags":"sd","ids":["b285116d","368be227","1c613e05","84658b28","2c224911"],"picks":["368be227","1c613e05","84658b28","2c224911","b285116d"]},
"Sidra · At the mirrors":{"tags":"sd","ids":["db85220b","929d9140","47d639b9","af7c88e2"],"picks":["929d9140","47d639b9","db85220b"]},
"Sidra · Entrance hallway":{"tags":"sd","ids":["5cc62e7d","cf6ef1b1","830aed65","cf0b8d4a","10d44b7f","f072f091"],"picks":["cf6ef1b1","cf0b8d4a","5cc62e7d","830aed65"]},
"Sidra · Garden walkway":{"tags":"sd","ids":["37e73272","841f872e","fc6b0ef0","1546a9fb","e5d0df08","998d0d85","ac1c3cb2","45f44607","9c23d068","840190a8","60243bfb","d3ef9669","bd96beac","ac48c97a","1cdee85b","10753790","8098b07b","0a87d0e2","a53569eb","8ac3b07b","aa7daeed"],"picks":["d3ef9669","ac48c97a","8ac3b07b","e5d0df08","60243bfb","37e73272","a53569eb","841f872e"]}
};
const place=list=>list.forEach(p=>{const id=String(p.id).slice(0,8);for(const n in SCENES)if(SCENES[n].ids.includes(id))p.album=n});
