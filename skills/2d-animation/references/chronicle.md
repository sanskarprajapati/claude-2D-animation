# Chronicle style

Comedy history told by a narrator. White ball heads, very heavy ink, one hard shadow, outlined sets with airbrushed light. The figures do not move smoothly: one drawing snaps to the next, and a slow camera keeps the picture alive. This file replaces the style block and steps 3 to 9 of `SKILL.md`. The timings were measured frame by frame on a professional channel of this kind.

Work at 1920x960 (2:1), 30 fps: set `TOON_SIZE=1920x960x30` **before** `toon` is imported.

## What is different from storytime

| | storytime | chronicle |
|---|---|---|
| Who talks | the character, lip sync | a narrator; characters react, short lines only |
| Change of pose | drawn in-betweens | a squash of 2 frames, then the new drawing |
| Drawings | 30 to 45 for 15 s | 1 or 2 per shot, 4 to 11 shots a minute |
| Shading | flat | soft gradient and one hard-edged shadow: load with `chron.load` or `chron.figure`, never `toon.load` |
| `motion.py` | must not say WEAK or JUMPY | poses jump on purpose: ignore JUMPY on a swap |

## The script

- **32 to 36 spoken words for 13 to 14 seconds**, in short flat sentences. The narrator stays calm, and the joke is in what he leaves out.
- The order that worked: who it is, one proud claim, the secret or the "but", the turn, **one line from a character**, then a silent look into the camera. "General Bruno never lost a battle. Forty wars, not a single defeat. His secret? He always arrived one day late. Until the day the enemy was late too." Rival: "Sorry! Sorry we're late!"
- **The joke must work with the sound off.** Two signposts, "BATTLE YESTERDAY" and "BATTLE TODAY", explained what an empty field could not. Give the image tool the exact words, two short lines at most, and read them in the result.
- **Everything that is heard must be seen.** A burp that was only a sound looked like a mistake. It needs its own drawing, then a reaction from the other character.
- **Make the change extreme.** A queen who was a little thinner looked the same as before. Stick arms, hollow cheeks, a collar that is too wide and a slipped crown read at once.
- End on a face. Hold it for half a second to a second after the last sound.

## The pictures: style board first

Words alone gave thin, sketchy lines and bodies that were too real. What worked was a **style board**: stills in the look you want, joined into one picture: close-ups for characters (see below). Make a second board for sets, 4 stills with few or no people.

Best is a board of your own pictures. When the user asks for it, frames of a channel they study may go on the board. Then:

- The board gives **line, shading, proportions and paint**. Characters, costumes, props and places are always new, and the prompt says so.
- Look at every result next to the board. Throw it out if anybody from the board can be recognised.
- The board and the comparison pictures stay private. No frame of it goes into a clip, a repo or a post.
- Do not present the result as that channel's work. As soon as you have 8 good pictures of your own, they become the new board.

**Send the board as the only picture.** This mattered more than any wording. With an older drawing of the character attached as well, the tool copied that drawing and ignored the board, whichever of the two came first. Describe the character in words.

### Character (edit, source = character board, 3:4)

> These close-ups define how an artist inks and shades. Make ONE NEW single drawing, not a board, by the same hand. Copy the HAND exactly, not the people.
> INK: dark brown-black brush ink. The outline round head and body is extremely heavy, smooth and solid, heaviest under the chin and on the shadow side. Inner lines are brush strokes that start thick and end in a sharp point; many stop halfway. No sketchy double lines, no hatching, never a clean even vector line.
> HEAD: big perfect white ball without ears or nose, as wide as the shoulders. One hard-edged curved shadow in warm mauve-grey along the side and bottom with a soft gradient inside. The lit part stays pure white.
> FACE: small, lopsided, pushed off centre. Eyes are flat black half-ovals cut off by a heavy straight eyelid stroke with pointed ends, one lower than the other; two tiny crease strokes beside the eye. Never cute, never round button eyes.
> HAIR: big swept locks with sharp pointed ends, three tones with hard edges and one pale streak.
> BODY: soft and simple, sloping shoulders, arms like soft tubes, simple mitten hands. Clothes in flat colour with two or three big angular hard-edged shadow planes.
> NEW CHARACTER, unlike anybody in the stills: NAME, AGE, BUILD. HAIR, HAT, CLOTHES, ONE PROP, POSE. EYES AND MOUTH AS SHAPES, not as a feeling: "open mouth as a crooked slanted box, grey upper part, small red tongue".
> Seen from the knees up, large in the picture, empty space around. Light from the LEFT OR RIGHT. Background: completely flat pure green #00FF00, nothing else, no text.

Make the character board from **close-ups**: heads and shoulders cut from the sharpest source there is (4K, not a 720p stream), 3 x 2, about 3800 px wide. A board of small full figures hides the ink, and the results look like clean stickers: even lines, two dots for eyes, no acting.

Draw from the knees up for most shots. The channel style lives in big heads. Draw a whole body only when the figure walks. Give the clothes a colour the set does not have: a navy coat in a blue hall disappears.

**Key colour:** green for most figures, flat blue `#0000FF` for anyone in green or teal. Measure the blue you get back (ours came out as `#1450EB`) and pass that as `key=`.

Hats, feathers and flags get cut off at the top: write "the whole hat and feather inside the picture, empty space above".

Lamps and fire: "the glass is solid opaque warm yellow, no glow around it". The glow is added in code.

### Next pose (edit, source = the finished character, no board)

> SAME character, same size, same very thick outline, same clothes and colours, same drawing style, feet on the same spot. NEW POSE, exaggerated like a cartoon key drawing: BODY, ARMS, HEAD, FACE. Background: one completely flat pure green #00FF00, no floor, no motion lines, no text.

Edits of a finished picture almost always worked the first time, when the prompt said what stays and then named **one** change:

> Keep this exact drawing: same man, same position and size, same pose, costume, ink and shading. Change only ONE THING. Background stays completely flat pure green #00FF00, no text.

- Open mouth: "filled very dark brown-black inside with a small red tongue". Without it the inside comes out flat grey.
- A flag or spear: "exactly ONE straight pole, held by the raised fist". Otherwise it breaks behind the head.
- Another time of day is a new picture of the same room, not a tint in code: a tint leaves the sunbeam on the floor at night. Same for a table before and after the meal.
- The same kind of place on another day: mirror it, change the sky, take out the smoke. Otherwise the cut looks like an error.

### Set (edit, source = set board, 16:9)

> These stills define a background-painting style. Make ONE NEW single full 16:9 picture, not a board, painted by the same artist in exactly the same hand: same dark ink outlines around every object, same slightly wonky simple shapes, same smooth gradients, same hard-edged slanted light and shadow planes, same large calm surfaces. A completely NEW place that is not in the stills: an EMPTY PLACE, seen from HEIGHT. 4 TO 6 OBJECTS AND WHERE THEY ARE. LIGHT FROM WHERE. COLOURS. Large empty area in the middle for characters. Do not include any person, animal or building from the stills. Nobody in the picture, no text.

### Look at every picture

Head a clean ball without nose or ears; eyes with a heavy lid and crease strokes, lopsided; lines that end in a point; one hard shadow; few folds; feet drawn; nothing cut off; no glow on the green; set really empty, no readable text. A hand has a clear shape.

## Putting it together: `scripts/chron.py`

| Call | Does |
|---|---|
| `figure(path, height, x, y, ink=5, flip, like, key, trim)` | cuts a figure from green, makes it `height` px tall with the feet at (x, y), and thickens the outline by `ink` px. `like=` first pose: same size and floor spot for all poses. `ink=6, trim=2` removes the last coloured specks on the edge |
| `load(path)`, `soft(im, 1.6)` | a set with its shading; a little out of focus |
| `light(im, lit, dark, side)` | fits a figure to the light of the set. `lit` is pure white and `dark` light (`#BDBCDD` at night): a dark tint makes the heads muddy and the picture cheap |
| `ground(set, x, y, rx, lean=1)` | dark patch under the feet and a long hard shadow away from the light. A plain oval looks computer-made |
| `lamp_light(im, x, y, r)` | warm pool of light with a hard edge on the figure that holds a lamp |
| `poses(f, [(0, A), (62, B)], foot)` | the right drawing at the right height |
| `enter(f, at)`, `stand(im, height, foot)` | a figure or prop that pops up |
| `zoom(im, x, y, z)`, `drift`, `punch(f, at, 1.45)` | the camera |
| `finish(im)` | bloom and darker corners, last |

Image tools draw the outline thinner than the style needs, also with a board. `ink=5` for a figure of 800 px fixes that. Figures drawn from the knees up stand with their feet below the picture edge (`y` = 1010 of 960) and need no `ground`. Put a lamp's glow on the set at full strength and on the figure at a quarter, or the ink turns foggy.

One shot, in short:

```python
import os, sys
os.environ["TOON_SIZE"] = "1920x960x30"                     # before toon is imported
sys.path.insert(0, "SKILL/scripts")
import chron as c, toon as t

man = lambda path: c.light(c.figure(path, 880, 880, 1010, ink=6, trim=2, like="art/smug.jpg"), "#FFFFFF", "#E6D3C2", side=-1)

def meet(f):                                                # he pops up on his name, cheers on "forty"
    bg, up = c.soft(c.load("art/tent.jpg"), 1.6), c.enter(f, 9)
    fig = c.poses(f, [(0, man("art/smug.jpg")), (66, man("art/cheer.jpg"))], (880, 1010))
    im = t.over(bg, c.stand(fig, up, (880, 1010))) if up else bg
    return c.finish(c.zoom(im, 1150, 300, 1.02 + .012 * f / t.FPS))

t.render(meet, 139, "out/meet.mp4")
```

## Timing (30 fps)

- **Pose swap:** 2 frames down to about 83 % height, new drawing on the 3rd frame, full height on the 6th, still from the 8th.
- **Camera:** always a zoom in or out of 0.8 to 1.2 % a second. Punch word: to about 1.45 in 6 to 8 frames. Aim at the forehead or higher (y about 300 of 960), or the hat is cut off.
- **Cuts:** 4 to 11 a minute in a long video. A 13 s joke needs 5 or 6 shots. Never cut to the same pose in nearly the same framing: let the shot run on and swap the pose, or change the framing clearly. **Pops** (figures, props, labels that appear): 26 to 51 a minute, on the word that names them.
- **One face** holds for 3 seconds at most, then a new drawing.
- **Walk:** two drawings. Leg up during the hop of 5 frames, both feet down in a crouch when it lands.
- **Entrance:** keep the figure fully outside for the first frames. An elbow at the edge looks like a mistake. One that runs in stops with the whole body inside, and the head stays in the same place when the pose changes.
- Props do not vanish in one frame. They shrink away in 4.
- Between pops the figure stands still. That is right for this style.

## Sound

Plucked strings under the voice, a small pop for each thing that appears, one dry effect for the silent ending (a cricket, a burp), then a short closing note. No two effects on the same moment. Mix to -14 LUFS. Transcribe the finished mix once: if the program hears every word, the music is not too loud.

## Order of work

Script, then voice, then `lips.py` for the time of every word. List the shots with one set and 1 or 2 poses each, and mark the words that get a pop. Draw, look, put together, check as in steps 9 to 11 of `SKILL.md`.

**Pictures:** a 13 s clip took 12 to 17, repairs included, when the cast was designed from close-ups at 4K. The first film in this style took far more, because the look had to be found.

**Fresh eyes found most of the faults above.** Show the clip to a new agent before the user sees it, and let it check three things: is the joke clear without sound, is every sound drawn, does any cut look like an error.

## Still weak

One drawing per pose means no real lip sync: switch between an open and a closed mouth on the words, and keep spoken lines under 2 seconds. Walking is a hop, not a walk. Fights and turning round are not solved.
