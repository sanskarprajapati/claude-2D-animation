# claude-2D-animation

A skill that lets Claude make short 2D animated clips from an idea, in three styles: funny **storytime** cartoons with voice and lip sync, dark, quiet **nightfall** films without words, and narrated **chronicle** history comedy.

Your image tool makes the drawings. Claude writes the code that turns them into animation. No video model, no training, and you can use any image tool that accepts a reference picture.

## Three styles, three commands

| Style | Type this | You get |
|---|---|---|
| **storytime** | `/storytime a man is afraid of his own toaster` | flat, funny, a character who talks |
| **nightfall** | `/nightfall a lost robot finds a lit window in the snow` | dark painted night, moonlight, no words |
| **chronicle** | `/chronicle a night watchman guards an empty museum` | history comedy, white ball heads, heavy ink, painted sets, a narrator |

If you installed it as a plugin, the full names are `/2d-animation:storytime`, `/2d-animation:nightfall` and `/2d-animation:chronicle`. In any other agent, just say the name: "make a clip in nightfall style about ...". If you name no style, the agent picks the one that fits your idea, or asks you.

### nightfall

Previews without sound. Click a picture to open the 1080p video.

| | |
|---|---|
| [![The scarf](images/8-the-scarf.gif)](videos/6-the-scarf.mp4) **The scarf** | [![The lantern](images/9-the-lantern.gif)](videos/7-the-lantern.mp4) **The lantern** |

### chronicle

Three clips of 13 to 15 seconds, 30 fps. The previews have no sound, and these clips need it: click a picture to open the video with the narrator.

| | |
|---|---|
| [![Odo's museum](images/10-odos-museum.gif)](videos/8-odos-museum.mp4) **Odo's museum** | [![General Bruno](images/11-general-bruno.gif)](videos/9-general-bruno.mp4) **General Bruno** |
| [![Pip the taster](images/12-pip-the-taster.gif)](videos/10-pip-the-taster.mp4) **Pip the taster** | |

### storytime

Four clips of 15 seconds, 1080p, 24 fps. Click a picture to open the video with sound.

| | |
|---|---|
| [![One trip](images/1-one-trip.gif)](videos/1-one-trip.mp4) **One trip** | [![Beep](images/2-beep.gif)](videos/2-beep.mp4) **Beep** |
| [![The plant](images/3-the-plant.gif)](videos/3-the-plant.mp4) **The plant** | [![The door](images/4-the-door.gif)](videos/4-the-door.mp4) **The door** |

## Install

In Claude Code:

```
/plugin marketplace add sanskarprajapati/claude-2D-animation
/plugin install 2d-animation@2d-animation
```

Or copy the skill folders yourself:

```bash
git clone https://github.com/sanskarprajapati/claude-2D-animation
mkdir -p ~/.claude/skills
cp -R claude-2D-animation/skills/* ~/.claude/skills/
```

Another coding agent can use it too: tell it to read `skills/2d-animation/SKILL.md`.

You need Python 3.10 or newer and ffmpeg. For the Python packages, ask Claude: "set up the 2d-animation skill". Or, if you cloned the repo, do it yourself:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r claude-2D-animation/skills/2d-animation/requirements.txt
```

## Use

Use one of the three commands above, or ask in your own words:

> Make a 15 second 2D cartoon about a man who is afraid of his own toaster.

Claude writes a small storyboard, designs a character for you to approve, makes the drawings with your image tool, animates them, adds the sound and checks the result.

**Image tools.** An MCP server or connector, an API key, or any website: in that case Claude writes the prompts, you save the pictures in a folder, and Claude goes on from there. Pictures may cost money on your service. Plan 30 to 45 pictures for a first version of a 15 second clip. Our finished clips took about 70 to 100 each, with all repairs.

**Voice.** A free local voice (Kokoro) is supported. Any WAV file works, also your own recording.

## How nightfall moves

A few painted pictures are cut into parts: head, coat, leg, shoe, scarf. Code moves every part on every frame, so no pose is swapped for another. The skill has the engine (`night.py`), a heavy walk with feet that stay on the ground (`gait.py`), cloth that follows a line, snow, rain, mist and lamp light, and a guide with prompts and rules ([nightfall.md](skills/2d-animation/references/nightfall.md)). It is good at slow, heavy movement, faces and weather. Running, fights and turning round are weak.

## How chronicle moves

A calm narrator tells a short, silly piece of history. The figures do not move smoothly: one strong drawing snaps to the next with a small squash, and a slow camera keeps the picture alive. So it needs few pictures, 12 to 17 for a 13 second clip. The skill has the code ([chron.py](skills/2d-animation/scripts/chron.py)) and a guide with the script pattern, prompts, timing and the mistakes we made ([chronicle.md](skills/2d-animation/references/chronicle.md)). It is good at faces, costumes and dry jokes. Lip sync, walking and fights are weak.

## Movement and emotion in storytime

A good style is not enough: a clip needs acting. The skill has the parts that make our clips move, and a guide that tells Claude which drawings each action and each feeling needs.

| | |
|---|---|
| ![Walk and push](images/5-walk-and-push.gif) **Whole body:** walk, bump, wind-up, effort, jump, with sweat, dust and shake | ![Bad news](images/6-bad-news.gif) **Emotion:** joy, shock, sadness, a hit on the head, deadpan |

- **Acting guide:** what to draw for joy, shock, fear, anger, effort and more, with frame numbers ([acting.md](skills/2d-animation/references/acting.md)).
- **Frame plans** of eight shots from our own clips ([shots.md](skills/2d-animation/references/shots.md)).
- **Code for movement:** a walk whose feet do not slide, overshoot, late hair, squash, tremble, breathing, swinging things.
- **Code for effects:** sweat, tears, hit marks, dust, broken bits, rain, steam, speed lines, shake.
- **Faces from one drawing:** eight feelings for small moments. Big moments get their own drawing.
- **Natural speed:** a table that says how many frames each kind of movement needs, and where to draw the steps between two poses.
- **A movement check:** `motion.py` measures the finished clip. It says WEAK when the clip is only a slide show, and JUMPY when steps between poses are missing.

![Eight feelings from one drawing](images/faces.jpg)

### Tested with a new character

A fresh agent got only this skill and one sentence: "a small old lady runs for the bus, and it leaves without her". It invented the character and made a first clip of 8 seconds with 40 pictures. An AI reviewer gave it 7 out of 10, but to a person it looked too fast, and drawings were missing between the poses.

So we made it again: 19 seconds, about 80 pictures, natural speed, and drawn steps between the poses.

[![The bus](images/7-the-bus.gif)](videos/5-the-bus.mp4)

A new AI reviewer that did not know how the clips were made gave this version 7.5 out of 10, and only 4 to the first one. What we learned is now in the skill: rules for natural speed, and a check that finds jumps.

## Try it without an image tool

The skill has four finished examples with all their drawings. In a clone of this repo, with the packages installed:

```bash
cd claude-2D-animation/skills/2d-animation/examples/walk-and-push
python shot.py
```

The others are `night-walk` (the nightfall style), `bad-news` and `one-shot`, a small talking shot made from only these four drawings:

![Four drawings](images/four-drawings.jpg)

## How storytime works

1. Write 3 to 5 shots with one joke.
2. Plan the acting: what the character thinks, one drawing for each thought, and the small drawings between them.
3. Lock one character sheet, and use it as the reference for every drawing.
4. Record the voice, and find out when every word and mouth shape comes.
5. Make key poses and in-betweens by editing the first drawing of each shot, so they line up.
6. Play the drawings, a new one every 2 frames at most, with a small move back before each big move, a small swing after it, blinks and lip sync.
7. Look at every frame, measure the movement, let a fresh agent review the clip, and repair it.

## What to expect

The four clips went through several rounds of repairs, about 360 pictures in total. AI reviewers, not people, gave them 7.5 to 8 out of 10, where 9 means as good as a professional channel. Faces, poses and jokes are the strong side. Big movements, detailed rooms and small things that change between shots are the weak side. In storytime, a new pose can still look like a jump between two pictures; smoother movement for this style is the next thing we work on.

## Characters

Theo (red T-shirt) and Dolly (plaid shirt) are our own characters, and you may use them. The flat look is inspired by storytime animation on YouTube. This project is not connected to any channel. Please do not use the skill to copy someone else's character or channel.

## License

[MIT](LICENSE)
