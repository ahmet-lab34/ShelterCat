# Shelter Cat (Week 7 studio, AI in Game Development)

Unity 6.3 (6000.3.5f2), built-in render pipeline, old Input Manager (`activeInputHandler: 0`). Made 2026-12-15.

## What's here
- `Assets/Scenes/ShelterCat.unity`: Floor (Plane x2 = 20 x 20), Player (Cube, WASD), Cat (empty root + Body capsule with Nose and ears), camera, light.
- `Assets/Scripts/Cat.cs`: slide 25 starter logic (wander / watch / flee), plus a `card` dropdown that loads the slide 24 numbers once when changed (`loadedCard` remembers it, so tuning isn't reset). Cat stays inside -9..9.
- `Assets/Scripts/CatTell.cs`: one tell chosen in the Inspector: Colour (red when fleeing), Size (x1.4 when fleeing), Bounce (hops while watching), Sound (meow on Wander -> Watch, 2 s cooldown). Only changes the Body child.
- `Assets/Scripts/PlayerMover.cs`: WASD / arrows, speed 5, clamped to -9.5..9.5.
- `Assets/Sounds/Meow.wav`: **placeholder** made by `Tools/GeneratorScripts/make_meow.py` (0.65 s). Replace with a real meow any time, keep the .meta.

## How things are built
- Scene is generated as YAML by `Tools/GeneratorScripts/build_scene.py` (fileIDs from 7310001). Re-running it overwrites the scene, so after the user edits the scene in Unity, change it with the unity-scene-yaml skill instead.
- Compile check: `dotnet build Tools/Check.csproj` with output paths in the scratchpad; must show `0 Error(s)`.
- `Build/ShelterCat.exe` is a batch-mode test build (`-buildWindows64Player`), safe to delete.

## Card numbers (slide 24)
| Card | speed | noticeDist | fleeDist | wait |
|---|---|---|---|---|
| Curious | 1.5 | 6 | 1 | 1-3 |
| Shy | 3 | 6 | 4 | 2-4 |
| Lazy | 0.8 | 2 | 1 | 4-8 |
| Restless | 4 | 3 | 2 | 0.3-1 |
