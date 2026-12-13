---
name: gate-scenes
description: Redo the scene list of an episode (labels, locations, one-line summaries, beats covered) in episodes/epNN.yaml.
---

# Scenes layer

Argument: `epNN`.

- 4 to 6 scenes. Add `s_reveal` (`product: true`) last only for an ad version Jackie asks for.
- `label`: an on-screen time label only where a jump matters ("Three weeks later", "Six days
  later"); otherwise null.
- `location`: New York specifics where they help (a ramen place on 9th, a stoop, the subway).
  Reuse locations to save generations.
- Every beat covered by at least one scene.
- The last scene lands as an image, not as an explanation.

Show the list as a table and say which shots no longer fit.
