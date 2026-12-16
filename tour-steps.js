// The tour of "Erased for The Line": one step per control, in the order a reader
// meets them. Engine: tour.js (shared with DeKalb's Empty Seats and Put to Death).
// Each step sets its own scene through window.APP, so Back and Next work in any order.
(function(){
'use strict';

var STEPS = [
  {at:'#map', say:'Saudi Arabia\'s far northwest, by the Red Sea. Each dot is a building in the Howeitat villages that UN experts say were forced out for NEOM.',
    act:function(){ APP.go('homes'); }},
  {at:'#play', say:'Play tells the story step by step, 2017 to today. The map flies to each place as it happens.'},
  {at:'#prev', say:'Go back or forward one step. The left and right arrow keys do the same.'},
  {at:'#slider', say:'Drag to any point in the story.'},
  {at:'#chapters', say:'Or jump to a chapter: the land, the evictions, the arrests, The Line, the sentences, the UN\'s warnings, and what it was all for.'},
  {at:'#card', say:'What happened at this step, who says so (UN, press, a rights group), and links to every source.'},
  {at:'#map', say:'Bright red: buildings that stopped showing in the satellite pictures at this step. Dark red: at earlier steps. White: the test sees no change, but a hand check found many of those gone too. A change in the pictures is not proof of demolition.',
    act:function(){ APP.go('gone2'); }},
  {at:'#map', say:'Only this step is in full color. Arrows and symbols from earlier steps turn gray and lose their labels, so the new ones stand out. Point at a gray one to light it up again. Here, the UN\'s letters of the week before are already gray.',
    act:function(){ APP.go('public'); }},
  {at:'#tally', say:'The running count. A gold mark shows what changed at this step.'},
  {at:'#placesBtn', say:'Every place the story has reached. Click one to fly there and list its steps.'},
  {at:'#details', say:'Point at anything on the map, a building, a prison, an arrow, for its details here.'},
  {at:'#modes', say:'UN letters: read the two letters word for word. The map follows the paragraph you are reading.'},
  {at:'#follow', say:'Follow keeps the camera on the story. Drag the map and it switches off; press it to go back.'},
  {at:'#nav', say:'Turn, tilt, pan and zoom. Hold a button to keep moving.'},
  {at:'#key', say:'The layers. Switch any of them off, or tap a building category to hide it.'},
  {at:'#aboutBtn', say:'How the buildings were judged and checked, what is uncertain, and every source.',
    act:function(){ APP.reset(); }}
];

// The intro plays the story; the tour waits for its button.
function start(){ Tour.start(STEPS, {seen:'neom-tour-seen', done:function(){ APP.reset(); }}); }
document.getElementById('tourBtn').addEventListener('click', start);
})();
