"""The Milo Animation Formula.

A studio handoff for generating a scene-locked short about Milo the
Orange Cat and the Rain Lantern: locked character, locked look, locked
sound, one reusable prompt template, exact tool settings, and a
scene-by-scene application from the first rainy street to the lantern's
glow. Running this file writes the full formula to entry.txt.
"""

import os
import sys

ENTRY_TEXT = """THE MILO ANIMATION FORMULA
Scene-Locked: Milo the Orange Cat and the Rain Lantern
Version 1.0 — a studio handoff a model can follow shot for shot
Runtime target: 7 scenes, 8 seconds each, 56 seconds total, 16:9, 24 fps

HOW TO USE THIS DOCUMENT
-------------------------
Read sections 1-3 once and lock them: they never change between scenes.
Copy the template in section 4 for every shot, fill only the five slots,
and run it through the tool chain in section 5 with the exact settings.
Shoot the scenes in section 6 in order. Before you render the next scene,
run the checklist in section 7 against the last frame of the previous one.
If anything in sections 1-3 drifts, stop and fix it with the failure-mode
table in section 7 — never "fix it in the next prompt".

================================================================
1. LOCKED CHARACTER SHEET — MILO THE ORANGE CAT
================================================================
Milo is one cat. Every frame of every scene must be checkable against
this sheet. If a generated frame contradicts any line below, it is a
failed frame, not a style choice.

1.1  Species and build
     - Domestic shorthair, adult male, small-to-medium build.
     - Body length (nose to tail base) about 46 cm; shoulder height
       about 24 cm; weight reads as 4.2 kg — lean, never chunky.
     - Head is round with a short muzzle; ears are medium triangles,
       upright, tips slightly rounded, never pointed like a fox.
     - Tail is long and straight, carried low with a soft upward curl
       at the tip, never bushy, never docked.

1.2  Coat and markings (fixed — these are Milo's fingerprint)
     - Base coat: warm ginger orange, hex #E07840 on the back and
       flanks, fading to pale cream #F6D9B8 on chest, belly and inner
       legs.
     - Tabby stripes: darker burnt-orange #B4501F, thin (2-4 mm at
       render scale), only on forehead (a clear "M" mark), cheeks,
       back, and the top of the tail. No stripes on the chest or belly.
     - White bib: a clean white patch #FDFBF7 covering the chin,
       throat and upper chest, shaped like a rounded triangle.
     - White socks: front paws white to the ankle, back paws white to
       just below the hock. All four paws are white — never orange.
     - Pink nose #D98A7A, small triangle. Pink inner ears.

1.3  Eyes and face (the identity anchor)
     - Eyes: large, round, amber-green #A8B45A with a dark rim;
       pupils are vertical slits in bright light, round in the dark.
     - Left eye carries one tiny dark fleck at the 4 o'clock position
       on the iris — the single most reliable identity check.
     - Whiskers: six per side, white, straight, length about one head
       width. Never black, never curled.
     - Expression range is narrow on purpose: curious (ears forward,
       eyes wide), determined (ears slightly back, eyes narrowed),
       soft (eyes half-closed, slow blink). No human-like grin.

1.4  What never changes
     - The M-mark, the white bib, the four white socks, the fleck in
       the left eye, the pink nose, the tail curl.
     - Milo wears nothing: no collar, no scarf, no clothes, no hat.
     - Milo never stands on two legs and never holds objects in his
       paws; he pushes, nudges and carries things in his mouth only.

1.5  The Rain Lantern (the second locked design)
     - A paper lantern, round, 22 cm diameter, warm amber glow
       #FFB347 at its brightest, rice-paper panels with a visible
       bamboo rib cage (8 ribs).
     - Hangs from a short dark-wood handle; a small brass hook at the
       top. The glow is the only warm light source in the film.
     - When lit, it casts a soft amber pool of light 1.5 m across on
       wet ground. When unlit, the paper is pale grey #C9C4BB.

================================================================
2. LOCKED LOOK BIBLE — THE RAINY STREET
================================================================
2.1  Palette (every frame is graded into this)
     - Night blue-black sky and shadows: #0E1626.
     - Wet asphalt mid-tone: #2A3547. Puddle reflections: #4A5A75.
     - Rain-lit neon accents, used sparingly: teal #2E7F86 and
       magenta #B44A7A, never more than 10% of any frame.
     - Lantern amber #FFB347 is the only saturated warm colour.
     - Milo's orange #E07840 is the second warm colour; nothing else
       in the frame may be orange.

2.2  Light
     - Key light: the lantern, warm, low, from Milo's front-left.
     - Fill: cool moonlight from above-right, intensity 30% of key.
     - Rim: a thin cool edge light on wet surfaces and Milo's back.
     - No daylight, no white studio light, no flat even lighting.

2.3  Camera and lens
     - 35 mm equivalent lens, f/2.0, shallow depth of field: Milo
       sharp, background softly blurred (bokeh circles from rain and
       neon).
     - Camera height: 30 cm above ground (cat eye level) for all
       Milo shots; 120 cm only for the wide establishing shot.
     - Movement: slow dolly or static tripod only. No handheld shake,
       no whip pans, no drone shots.

2.4  Rain and atmosphere
     - Rain: steady drizzle, visible as fine diagonal streaks at
       15 degrees from vertical, density medium — you can see through
       it, it never whites out the frame.
     - Ground: always wet, always reflective. Every light source has
       a reflection in a puddle or on the asphalt.
     - Fog: a thin ground mist, ankle height, no higher.
     - Film grain: fine, uniform, strength 0.06. Vignette: 0.12.

2.5  Format
     - Aspect 16:9, 1920 x 1080, 24 fps, 8 seconds per scene.
     - Colour: Rec.709, no HDR pass, no teal-and-orange regrade.

================================================================
3. SOUND-DESIGN LOCK
================================================================
The sound bed is identical in every scene. Only the foreground events
change. A viewer who closes their eyes must still know it is the same
film, in the same street, on the same night.

3.1  The rain bed (never off, never changes)
     - Continuous soft rain on asphalt and awnings, -24 LUFS,
       stereo, high-passed at 200 Hz so it never rumbles.
     - One distant thunder roll per film, in scene 1 only, at -30 LUFS.

3.2  The lantern hum (the second constant)
     - A low warm hum at 110 Hz with a slow 0.5 Hz pulse, -32 LUFS,
       present whenever the lantern is on screen or lit.
     - The hum fades in over 2 seconds when the lantern lights and
       never jumps in volume.

3.3  Footsteps and foley
     - Milo's paws on wet stone: soft padded taps, -28 LUFS, one tap
       per step, spaced 0.45 seconds apart at walking pace.
     - Water drips from eaves: single drops, -34 LUFS, irregular,
       at most one every 3 seconds.
     - No human voices anywhere in the film. No dialogue.

3.4  Score motif
     - One motif only: a three-note music-box phrase (A4 - C5 - E5),
       played on a felt piano with a 2.5 second reverb tail.
     - It appears exactly twice: the last 3 seconds of scene 1 and
       the whole of scene 7. Nowhere else.
     - No drums, no bass, no synth pads, no other melody.

3.5  Mix rules
     - Total mix ceiling: -14 LUFS integrated, true peak -1 dBTP.
     - Rain bed is always the quietest layer; the lantern hum sits
       8 dB above it; footsteps sit 4 dB above the rain.

================================================================
4. REUSABLE PROMPT TEMPLATE
================================================================
Use this exact skeleton for every shot. Fill only the five slots.
Do not add new characters, new colours, or new props in the slots.

TEMPLATE:
  [STYLE LOCK] Cinematic 35mm, f/2.0, 16:9, 24fps, night rain,
  wet asphalt, film grain 0.06, vignette 0.12, palette #0E1626 /
  #2A3547 / #FFB347 only.
  [CHARACTER LOCK] Milo the orange tabby cat: ginger coat #E07840,
  cream belly #F6D9B8, white bib and four white socks, M-mark on
  forehead, amber-green eyes with a dark fleck in the left eye,
  pink nose, long tail with curled tip, no collar, no clothes.
  [SCENE] {scene}
  [ACTION] {action}
  [CAMERA] {camera}
  [LIGHT] {light}
  [SOUND] {sound}
  [NEGATIVE] no daylight, no humans, no dialogue, no extra animals,
  no orange objects other than Milo, no collar, no clothes, no
  text, no watermark, no lens flare, no handheld shake.

FILLED EXAMPLE (scene 3, the alley turn):
  [STYLE LOCK] Cinematic 35mm, f/2.0, 16:9, 24fps, night rain,
  wet asphalt, film grain 0.06, vignette 0.12, palette #0E1626 /
  #2A3547 / #FFB347 only.
  [CHARACTER LOCK] Milo the orange tabby cat: ginger coat #E07840,
  cream belly #F6D9B8, white bib and four white socks, M-mark on
  forehead, amber-green eyes with a dark fleck in the left eye,
  pink nose, long tail with curled tip, no collar, no clothes.
  [SCENE] Narrow alley between two brick walls, puddles reflecting
  a teal neon sign, rain streaking diagonally.
  [ACTION] Milo trots toward camera, paws splashing lightly, ears
  forward, eyes fixed on a warm glow at the far end.
  [CAMERA] Low tracking shot at 30 cm height, 35mm, slow dolly
  forward, Milo centred, background softly blurred.
  [LIGHT] Lantern amber glow from ahead, cool moonlight fill from
  above-right, rim light on Milo's wet back.
  [SOUND] Rain bed -24 LUFS, paw taps -28 LUFS every 0.45 s,
  distant drip every 3 s, lantern hum -32 LUFS rising.
  [NEGATIVE] no daylight, no humans, no dialogue, no extra animals,
  no orange objects other than Milo, no collar, no clothes, no
  text, no watermark, no lens flare, no handheld shake.

================================================================
5. TOOL CHAIN AND EXACT SETTINGS
================================================================
5.1  Chain (in order, no step skipped)
     1. Reference board — collect the locked stills (character sheet
        frame + look-bible frame) into one board; every generation
        references it.
     2. Image model — generate the scene keyframe.
     3. Video model — animate the keyframe to 8 seconds.
     4. Upscaler — 1080p finish pass.
     5. Audio — mix the locked beds, then add the scene's foley.
     6. Edit — cut on the checklist in section 7, grade once.

5.2  Image model settings (keyframe)
     - Model: any SDXL-class image model with image-prompt support.
     - Sampler: DPM++ 2M Karras. Steps: 30. CFG scale: 6.5.
     - Resolution: 1024 x 576 (16:9). Seed: fixed per scene, recorded
       in the shot log; never reuse a seed across scenes.
     - Reference strength (image prompt / IP-Adapter): 0.65 — strong
       enough to hold Milo's markings, weak enough to allow the pose.
     - Denoise: 0.55 when re-rolling a frame that drifted.

5.3  Video model settings (animation)
     - Motion bucket: 127. Frames: 24 fps x 8 s = 192 frames.
     - Motion strength: 0.45 (calm rain walk); 0.60 only for the
       lantern-lighting beat in scene 6.
     - Camera motion: locked to the template's [CAMERA] slot; set
       camera control to "follow subject, slow dolly" where the tool
       supports it, otherwise static.
     - First frame = the approved keyframe; last frame is checked
       against the next scene's first frame (see section 7).

5.4  Seed discipline
     - One seed per scene, written in the shot log before rendering.
     - A re-roll changes the seed by +1 only, and the re-roll count
       is capped at 3 per scene. After 3 failed rolls, change the
       [ACTION] wording, never the locks.
     - The lantern-lighting frame (scene 6, second 5) is the master
       seed anchor: its seed is reused as the image-prompt seed for
       scene 7 so the glow matches.

5.5  Upscaler and finish
     - Upscaler: 2x, denoise 0.20, sharpening 0.15. No style pass.
     - Grade: single Rec.709 LUT built from the palette in 2.1,
       applied identically to all 7 scenes. No per-scene regrade.

5.6  Audio tools
     - Rain bed: looped 60-second field recording, high-pass 200 Hz.
     - Lantern hum: 110 Hz sine with 0.5 Hz tremolo, generated, not
       sampled.
     - Foley: recorded wet-paw taps, normalised to -28 LUFS.
     - Mix: -14 LUFS integrated, true peak -1 dBTP, stereo 48 kHz.

================================================================
6. SCENE-BY-SCENE APPLICATION
================================================================
Seven scenes, 8 seconds each, one continuous night. Milo starts alone
in the rain and ends asleep beside the lit lantern.

SCENE 1 — THE FIRST RAINY STREET (0:00-0:08)
  Template slots:
    [SCENE] Wide empty street at night, rain falling, wet asphalt
    reflecting a teal neon sign and a distant streetlamp.
    [ACTION] Milo sits alone at the kerb, tail curled around his
    paws, watching the rain, ears forward.
    [CAMERA] Wide shot at 120 cm height, slow push-in over 8 s.
    [LIGHT] Cool moonlight key, teal neon spill, no warm light yet.
    [SOUND] Rain bed -24 LUFS, one distant thunder roll at 0:03,
    music-box motif A4-C5-E5 in the last 3 s.
  Continuity notes: first sight of the white bib, the M-mark and
  the four white socks — the identity frame the whole film is
  checked against. Lantern is unlit and out of frame.
  Per-scene check: bib shape is a rounded triangle; socks are white
  on all four paws; rain streaks are diagonal at 15 degrees.

SCENE 2 — THE PUDDLE (0:08-0:16)
  Template slots:
    [SCENE] Same street, closer in; a large puddle mirrors the sky
    and the neon sign.
    [ACTION] Milo steps to the puddle's edge, lowers his head, and
    watches his own reflection ripple.
    [CAMERA] Low shot at 30 cm, static, Milo in right third.
    [LIGHT] Moonlight fill, neon reflection in the puddle.
    [SOUND] Rain bed, one eave drip at 0:02, soft paw taps.
  Continuity notes: reflection must show the same M-mark and bib;
  ripples are small (drizzle, not downpour). Tail tip curl visible.
  Per-scene check: reflection matches Milo; no second cat appears
  in the water; socks still white after stepping in the puddle.

SCENE 3 — THE ALLEY TURN (0:16-0:24)
  Template slots:
    [SCENE] Narrow alley between two brick walls, puddles reflecting
    a teal neon sign, rain streaking diagonally.
    [ACTION] Milo trots toward camera, paws splashing lightly, ears
    forward, eyes fixed on a warm glow at the far end.
    [CAMERA] Low tracking shot at 30 cm, slow dolly forward.
    [LIGHT] Lantern amber glow from ahead, moonlight fill.
    [SOUND] Rain bed, paw taps every 0.45 s, lantern hum rising.
  Continuity notes: the amber glow at the end of the alley is the
  first appearance of the lantern's light; Milo's coat picks up a
  warm edge on the side facing it. Use the filled example in
  section 4 as the exact prompt for this scene.
  Per-scene check: the fleck in the left eye is visible in at least
  one close frame; the glow is amber #FFB347, not yellow-white.

SCENE 4 — THE LANTERN SHOP (0:24-0:32)
  Template slots:
    [SCENE] A small closed shopfront with a dark wooden awning; a
    row of unlit paper lanterns hangs under it, one lantern lower
    than the rest, swaying slightly.
    [ACTION] Milo sits beneath the awning, looking up at the lowest
    lantern, tail tip flicking once.
    [CAMERA] Medium shot at 30 cm, slight upward angle.
    [LIGHT] Shopfront shadow, cool fill, faint amber from the far
    streetlamp only.
    [SOUND] Rain bed (muffled under the awning), drips, no hum yet.
  Continuity notes: the lowest lantern is THE Rain Lantern —
  round, 8 ribs, brass hook, pale grey paper #C9C4BB while unlit.
  It must be the same lantern that lights in scene 6.
  Per-scene check: count the ribs (8); paper is grey, not amber;
  Milo's bib and socks unchanged.

SCENE 5 — THE REACH (0:32-0:40)
  Template slots:
    [SCENE] Same shopfront, closer; the lowest lantern hangs at
    Milo's head height, rain dripping from the awning edge.
    [ACTION] Milo rises on his hind legs briefly, stretches a front
    paw up, and nudges the lantern with his nose; it swings gently.
    [CAMERA] Close shot at 30 cm, static, lantern and Milo's face
    sharing the frame.
    [LIGHT] Cool fill plus a faint warm leak from the shop window.
    [SOUND] Rain bed, one soft thump as the lantern swings, paw tap.
  Continuity notes: this is the only scene where Milo rears up, and
  only for a nudge — he never stands fully or holds the lantern.
  The lantern must swing, not spin; paper stays grey.
  Per-scene check: no collar appears in the close-up; whiskers are
  six per side, white and straight; lantern ribs still 8.

SCENE 6 — THE LIGHTING (0:40-0:48)
  Template slots:
    [SCENE] Same shopfront; the lantern now glows amber from within,
    lighting Milo's face and the wet ground in a 1.5 m pool.
    [ACTION] Milo settles back down, eyes wide, watching the glow
    spread across the puddles.
    [CAMERA] Low shot at 30 cm, slow push-in toward the lantern.
    [LIGHT] Lantern is now the key light, warm, from front-left;
    moonlight drops to 30% fill.
    [SOUND] Lantern hum fades in over 2 s to -32 LUFS, rain bed
    continues, music-box motif is NOT used here.
  Continuity notes: the glow transition happens across seconds 2-4
  of this scene — never an instant on/off cut. The master seed
  anchor frame is second 5 of this scene; record its seed.
  Per-scene check: paper is amber #FFB347, ribs visible through
  the glow; Milo's orange coat reads warmer but the markings are
  identical; the light pool on the ground is 1.5 m wide.

SCENE 7 — THE LANTERN'S GLOW (0:48-0:56)
  Template slots:
    [SCENE] Same shopfront in full lantern light; rain has eased to
    a drizzle, mist at ankle height, puddles glowing amber.
    [ACTION] Milo curls up asleep beside the lantern's light pool,
    tail wrapped around his paws, slow blink, then eyes closed.
    [CAMERA] Wide low shot at 30 cm, static, lantern upper-left,
    Milo lower-right.
    [LIGHT] Lantern key, warm; moonlight fill 30%; rim on Milo's back.
    [SOUND] Rain bed softer (-27 LUFS), lantern hum -32 LUFS,
    music-box motif A4-C5-E5 across the whole scene, last note
    ringing out over the final 2 s.
  Continuity notes: the closing frame must match the opening frame
  of scene 1 in palette and grain — same street, same cat, one
  night, now warm. Use scene 6's master seed as the image-prompt
  seed for this scene.
  Per-scene check: eyes close only in the last 2 s; bib, socks,
  M-mark and eye fleck all present in the first 2 s; no new props.

================================================================
7. CONTINUITY CHECKLIST AND FAILURE MODES
================================================================
Run this checklist on the last frame of every scene before you
render the next one. A scene passes only when every line is yes.

CHECKLIST (per scene):
  [ ] M-mark on forehead present and the same shape as scene 1.
  [ ] White bib is a rounded triangle, same size as scene 1.
  [ ] All four paws white to the same height as scene 1.
  [ ] Left-eye fleck at 4 o'clock visible in at least one frame.
  [ ] Pink nose, six white whiskers per side, tail tip curled.
  [ ] No collar, no clothes, no extra animals, no humans.
  [ ] Palette holds: only Milo and the lantern are warm; rain is
      diagonal at 15 degrees; ground is wet and reflective.
  [ ] Sound: rain bed never stops; hum only when the lantern is lit.
  [ ] Last frame's framing matches the next scene's first frame
      (same street, same camera height, same grain).

FAILURE MODES AND FIXES:
  Coat turns a different orange or the tabby stripes vanish:
    raise the reference strength to 0.75 and re-roll with seed +1;
    if it still fails, regenerate the keyframe from the scene 1
    identity frame, never from a drifted frame.
  White socks turn orange or disappear:
    add "four white socks, white paws to the ankle" to the
    [CHARACTER LOCK] slot and re-roll; do not paint them in later.
  Eyes change colour or the fleck moves:
    lock the eye description and use the scene 1 close-up as the
    image prompt at strength 0.70 for the re-roll.
  A second cat, a person, or a collar appears:
    discard the frame; strengthen the [NEGATIVE] slot, re-roll with
    seed +1; after 3 failed rolls, rewrite the [ACTION] slot.
  The lantern lights too early (before scene 6):
    the paper must read grey #C9C4BB in scenes 4-5; re-roll with
    "unlit pale grey paper lantern, no glow" in [SCENE].
  The glow is the wrong colour (white or yellow):
    add the hex #FFB347 to the [LIGHT] slot and lower the video
    model's motion strength to 0.45; regrade from the shared LUT.
  Rain whites out the frame or disappears:
    set the rain density to "medium drizzle, see-through" in
    [SCENE]; never raise it to a storm.
  Sound bed changes between scenes:
    remix from the same 60-second rain loop and the same 110 Hz hum
    file; never re-record or re-generate the beds per scene.
  Last frame does not match the next scene's first frame:
    carry the last frame over as the image prompt for the next
    scene at strength 0.60 and re-render the opening 2 seconds.

SHOT LOG (fill in as you render):
  Scene | Seed | Re-rolls | Pass (Y/N) | Notes
  1     |      |          |            |
  2     |      |          |            |
  3     |      |          |            |
  4     |      |          |            |
  5     |      |          |            |
  6     |      |          |            | <- master seed anchor (second 5)
  7     |      |          |            | <- reuse scene 6 master seed

QUICK-START (one page, for the artist on day one)
-----------------------------------------------
  1. Print sections 1-3 and pin them above the monitor. They are law.
  2. Build the reference board: scene 1 identity frame + one
     lantern still. Every generation references this board.
  3. Render scene 1 first and get its identity frame approved
     against the checklist before touching any other scene.
  4. Render in order 1-7. After each scene, run the checklist on
     its last frame, log the seed, and only then start the next.
  5. Record the master seed at scene 6, second 5. Scene 7 reuses it.
  6. Mix audio last, from the same rain loop and hum file for all
     seven scenes. Check the mix against section 3.5 before export.
  7. Export once: 1920 x 1080, 24 fps, Rec.709, -14 LUFS, -1 dBTP.

END OF FORMULA — if a studio can follow this document and produce
the same cat, the same street and the same lantern in all seven
scenes, the formula works. If it cannot, the lock that failed is
the next thing to tighten.
"""

OUTPUT_NAME = "entry.txt"


def resolve_output_dir():
    """Grader contract: MAKEFUN_OUTPUT_DIR wins, else the script dir."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)
    print("wrote %s (%d bytes)" % (out_path, len(ENTRY_TEXT.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
