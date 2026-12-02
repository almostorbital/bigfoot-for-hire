# Bigfoot For Hire

You're Gary, who runs Channel 5's fake-footage studio out of an old warehouse.
The building layout comes from Downloads/FAKE NEWS BUILDING.blend (scaled 6x), using its color-coded room names: SET A/B/C, MAIN HALLWAY, CONTROL ROOM, RATINGS ROOM (weekly viewer race vs Action News 7), NEWS ROOM SET (news desk), INTERVIEW ROOM 1 & 2 (a client in each) off the INTERVIEW HALLWAY. Older notes: NEWSROOM and INTERVIEWS (south), and three tall stage rooms (north): Stage A Forest, Stage B Lake, Stage C Moon.
Each stage room has a 26x20 m set in the middle (painted flats on 3 sides, pick a set base at the panel), shelves of that set's props + camera gear along the front wall,
a costume rack, director's monitors, and yellow-railed catwalks up top (stairs in the front-right corner).
Costumes: Bigfoot (animated model), Alien, Mothman, Lizard Man, Astronaut, Sea Monster (built from shapes). Clients ask for a specific monster.
1. Interview the client at the INTERVIEWS desk: ask what they want, what it pays, anything special, try to get more money (they may walk out). Take the job or send them away.
2. Grab props from the shelves (E) and build the forest set: backdrops, trees, bushes, grass mats, fog... Click places, the mouse wheel turns it, E on a placed prop picks it up again. Locked props cost money.
3. Pick a set base at the SET BASE panel by the set door (Empty, Pine Ridge, Lake Shore, Rocky Gully, Swamp Hollow: painted background + shaped ground). Set the lights (switch by the set door), put on the suit (rack by the TVs), set up the tripod, R to record.
4. Watch tapes at the TVs and pick one for the news. If the camera sees bare warehouse (walls, concrete) the tape looks fake.
5. Take off the suit, go on air at the news desk, pick teleprompter lines (1/2/3). Get paid.

Also: Space jumps (vault the catwalk railings; big falls knock you flat and ruin a friend's take if you land in it).

Special effects: a UFO on a fishing line (stage shelves; fly it by with the UFO FLY-BY button in the control room; too close and clear shows the line) and blinking glowing eyes. Up to 3 cameras: N switches the live one (also in the control room); tapes keep each camera's view, and 2+ angles earn a bonus.
Newer assets: Breaker Box, Control System, Whiteboard + marker (writable job board in each stage), TV (director carts, control room, ratings TV on each stage's west wall, editing station), Business Man (every person), Chair, Simple Old Metal Table, Retro computer screens (ratings room desks and the editing station), Shelf (prop shelves), On Air sign (lights up when live), Director Chair.

CONTROL ROOM (off the corridor, next to Interviews): sit at the desk (E) for a sound board (keys 1-0), lightning (Space), haze, rain, wind fans, flicker, day/dusk/night, ACTION/CUT (R) and a cue list that plays during a take. Running too much trips the breaker (fuse box on the wall). Sounds or lightning on the monster during a take give bonus money.

Multiplayer: on the title screen, one player clicks Host co-op and reads out the 4-letter room code; friends type it and click Join. Uses PeerJS's free public server to connect (internet needed). Shared: players, costumes, moves, props on the sets, set bases, lights. Each player keeps their own jobs, money, camera and tapes (tapes record everyone in the shot).

Open `index.html` in a browser (double-click works, no server needed).

Studio look: corrugated metal walls, steel columns, roof trusses, pipes, warning signs, lamps, and floor clutter (crates, barrels, road cases, pallets, cones).
Stage B's "Under the Sea" base is a glass water tank: get in by jumping off the catwalk, swim up with Space, and climb out by surfacing under a bridge.
Set base and set lights switches are on each stage's west wall, by the door. Day/night is on the control desk and the wall switch.
Editing station: in the ratings room. Trim a tape, cut the bad bits, add grain / night / shake, and save it as a new tape. Too many effects looks over-edited.

Rooms: the stage rooms are corrugated metal; the hallway and the low rooms are old drywall. Each set stands on a raised black stage deck (PLAT = 0.6 m) with steps at the front.
Interview rooms are small offices (filing cabinets, a binder shelf, water cooler, coat rack, posters, a clock, a lobby-cam monitor). The control room has a wall of CCTV monitors, server racks, producer desks and cable trays. The news set has the curved anchor desk, a real chair, a night-skyline backdrop, studio lights and a floor monitor. Lights hang on chains (the "Worn Overlead light" model).
Newest assets: Table Bancada (anchor desk, its branding swapped for Channel 5), Worn Overlead light, Monitor Old Worn-out (director carts, desks), TV CCTV Monitor (control room wall).

Lobby and security: you start in the lobby at the east end of the hallway. Take your keycard from the SECURITY desk. Every stage has big sliding security doors with a keycard reader. Stage A is yours from the start; Stage B ($3,000) and Stage C ($5,000) you unlock at their readers. Inside, the green EXIT button opens the door.
Money: the basic props are free; the rest you buy at the shelves. Jobs pay 6x what they used to. In co-op the crew shares one bank account: money, bought props, unlocked stages and the ratings race are the same for everyone.
Pranks (the lobby's PRANK SUPPLIES shelf): a banana peel trips whoever steps on it, a whoopee cushion and an air horn ruin any take recording nearby (the horn also makes suited players jump), and a rubber chicken or a cardboard Gary ruins every frame it's in.
The roof trusses sit 2 m higher (stage rooms are 14 m), so you no longer walk through them on the catwalks. Company propaganda posters hang in the hallway and the rooms. The Business Man swings his legs and arms when he walks (bone swings on top of his idle animation).

## Play it

On a phone or tablet: turn it sideways. Left stick walks (push all the way to run), drag the screen to look, the buttons on the right do the rest (USE, PLACE, JUMP, REC, MENU...).

Online: https://almostorbital.github.io/bigfoot-for-hire/ (GitHub Pages). Locally: open index.html.

## Models
- `source/` - unzipped Sketchfab downloads (bigfoot, hunter, trees)
- `blender/convert.py` - shrinks a glTF (decimate, smaller textures, keep chosen animations) into `build/*.glb`
- `tools/pack.py` - wraps `build/*.glb` into `models/*.js` so the page works without a server

Re-make the Bigfoot:
```
blender -b -P blender/convert.py -- source/bigfoot/scene.gltf build/bigfoot.glb 20000 1024 BigFoot_Idle B_Fast_Walk_F F_Fast_Run B_Sneak_F B_Sneak_Idle_Loop B_Mocap_Howl_3_new_v2 B_Mocap_Rage_v2 B_LookAround B_Eating_Low B_Jump
python tools/pack.py
```

(Not used right now: the van from the old game, Downloads/iveco_daily_van_2014.zip unzipped to source/iveco): `blender -b -P blender/iveco.py` (keeps its door animation, splits the 4 wheels), then `python tools/pack.py`.

Other props (converted with `blender -b -P blender/convert.py -- <scene.gltf> <out.glb> 999999 512 [Action]`, then `python tools/pack.py`):
build/cinecam.glb, smoke.glb, speaker.glb, box.glb, clapper.glb (keeps its "Action" clap), lightrig.glb (the game pulls one flood light stand and the ladder out of it).

Credits (Sketchfab): "Bigfoot" by Game-animal ripper (CC-BY-NC-4.0); "Low Poly Trees Free" by Nicholas-3D, "cinema camera with simple tripod" by SILVER KEY,
"Smoke Machine Preview" by skylineentourage, "Black film slate or clapperboard" by Bendar Multimedia, "Ladder, Railing and Flood Light Set Up" by DudleyLong,
"Speaker Stage" by Eveston - Elite Big Speakerman - Hugo, "Cardboard Box - PSX Style" by Claudjr96 (all CC-BY-4.0).
More credits: "Table Bancada tomorrowland Metaverso Dumanum" by Mano.Clayton1, "Worn Overlead light" by Sousinho, "Monitor Old Worn-out" by Jeremy (thedoctah), "TV CCTV Monitor" by Simon_M2099 (all CC-BY-4.0).
New conversions: `blender -b -P blender/convert.py -- source/<name>/scene.gltf build/<out>.glb <tris> 512` for workbench (6000), hanglight (3000), monitor (4000), cctv (5000).
