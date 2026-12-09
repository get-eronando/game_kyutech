# KYUTECH LIFE 3D — Door 1 Interior v9.3

Open `index.html` in a browser supporting WebGL 2. This game is self-contained and works offline. No install or external assets are required.

## Door 1 — v9.3: swap elevator and staircase
- After the vestibule, straight ahead remains the toilet and right remains the long corridor. In the left branch, the staircase now occupies the far wall (away from the vestibule), and the elevator occupies the opposite wall (toward the vestibule).
- Rotated and relocated both physical meshes, moved the stair alcove and opening, closed the former stair opening, and updated collision, navigation targets, mats, minimap labels and the interior location HUD.
- Existing safe v9.1/v9.2 save positions remain valid; positions obstructed by the change return to the vestibule without losing mission progress.
- Executed actual game JS under mocked DOM/WebGL: all six interior routes, cross-branch navigation, collision, lift/stair interactions, save migration, 12 exterior connections and five academic missions passed. Exterior and lab mesh signatures, other interior targets, campus layout and mission data matched v9.2. Updated Playwright assertions, but the full browser suite and GPU rendering were not run. Dimensions remain estimates; floor travel and restroom interiors remain unimplemented.

## Door 1 — v9.2: straight-ahead toilet
- The user clarified that straight ahead after the vestibule is the toilet, not a wall. Only this entrance area has been revised: an open, walkable approach with white door fronts and a WC sign, a sixth interior navigation destination, and updated minimap, site plan and location label.
- Left elevator and facing staircase, right corridor, exterior geometry, lab geometry, existing navigation targets and academic missions remain unchanged. The WC approach dimensions and signs are approximate; the actual restroom interior behind the doors is not reconstructed because its layout is not supplied.
- v9.1 saves remain compatible. New saves inside the toilet approach also reload normally.
- Validation with actual game JavaScript under mocked DOM/WebGL: finite geometry; straight-ahead access; surrounding collision; all six interior routes and four toilet-to-existing-destination routes; interaction; save/reload; exit; all 12 exterior routes and five missions. Compared exterior and laboratory mesh hashes, existing interior destinations, exterior layout and mission data against v9.1: identical. Real GPU rendering and the full Playwright suite have not been run for v9.2.

## Door 1 — v9.1: corrected layout (straight-ahead wall superseded in v9.2)
The user clarified the orientation from the entering player's viewpoint. After walking straight through the vestibule, the player reaches a T junction:
- **Left:** elevator and staircase in the same lobby, directly facing each other across the lobby.
- **Right:** long corridor, perpendicular to the entry direction.
- Straight ahead: wall; no corridor continuation.

The elevator, stair and corridor meshes, wall openings, collision geometry, navigation targets, minimap and arrival-oriented interior plan were updated together. Existing Door 1 interior saves from v9.0 migrate to the vestibule while preserving character and academic progress. New interior saves preserve position normally.

Validation of v9.1: executed the actual game JavaScript with mocked DOM/WebGL; checked finite mesh coordinates, direction relative to entry heading, aligned opposing elevator and stair positions, wall and stair collision, all five interior routes plus inter-branch navigation, save/reload and migration, return through Door 1, all 12 exterior connections and five academic missions. All checks passed. The Playwright test file was updated; full real-browser/GPU rendering and end-to-end Playwright execution remain unverified.

The relative layout follows the user's directions. Exact dimensions and unobserved details are estimated; elevator travel and upper-floor stairs are not implemented.

## Door 1 — v9.0 (original reconstruction; layout superseded by v9.1)
- Follow the covered bicycle parking aisle to the west-side Door 1 and press E to enter. Walk through the glass vestibule to the lift lobby, stair alcove or long corridor. Return to the vestibule and press E near the exterior threshold to go back to campus.
- The nine interior photos supplied by the user were used as visual references: automatic sliding entrance, open inner glazed doors, green and gray mats, orange-trimmed elevator, wall notices, fire cabinet, brown door, navy stairs and wood handrail, and a long corridor with repeated doors.
- Choose a local destination using the minimap dropdown. M opens a separate ground-floor schematic. The academic mission state and selected character are preserved on entry and exit.
- This is an approximate ground-floor scene with a portal transition; the dimensions and relative orientation of interior branches are not surveyed. Elevator travel, ascending the stairs, and rooms behind closed doors are not implemented. Door 2 and the original Tower entrance/laboratory remain as before. The new reference photos themselves are not redistributed.
- Verification: JavaScript syntax compiled, Door 1 generated 15,948 finite mesh vertices before the final exterior-only refinement, all five interior routes were sampled for collision clearance, the Door 1 round trip preserved mission state, and all 12 exterior connections passed in a mocked WebGL/DOM harness. The Playwright regression suite is updated; it has not been rerun end-to-end in a browser for v9.0. Actual WebGL rendering has not been validated.

## Changes from v7.0 to v8.0
- Male player: white hoodie, dark swept hair, gray-blue eyes, navy trousers and wristband.
- Female player: long brown hair, blue eyes, white shirt and blue tie, blue backpack and held yellow book.
- The four outdoor walking NPCs use the same two student meshes (two male, two female); routes and speeds unchanged. The indoor lab student also uses the new female mesh; the stationary professor remains unchanged.
- Reference portraits in the selector are the supplied illustrations, not rendered screenshots. The actual character meshes are fully 3D procedural models. Trousers/shoes and unseen surfaces are reconstructed.
- The character-only shading and pose cache are new. Campus geometry, collision, camera steering, routes, mission data and save key are preserved.

## Controls
W/S or up/down: move; A/D or left/right: turn; Shift: sprint; mouse drag optional; E: interact; V: change view; M: site plan; Esc: pause/character selection.

## Validation
`test_logic.py` uses Playwright with a mocked WebGL context. It verified finite generated mesh coordinates in idle/walk/run poses, both avatar selections, NPC gender assignment, camera steering, 12 route connections, and all five missions. Browser WebGL2 initialization is unavailable in the testing environment, so interactive GPU rendering and frame rate are unverified. `character-preview.png` is a separate CPU-rendered inspection of the actual geometry, not an in-game screenshot. The model is stylized and approximates the source illustrations, not a pixel-identical or AAA-quality reconstruction.

## Run locally

```bash
git clone https://github.com/get-eronando/game_kyutech.git
cd game_kyutech
python3 -m http.server 8000
```

Open http://localhost:8000 in Chrome or Safari with WebGL 2 enabled. You can also open `index.html` directly. All runtime images and game code are embedded in that HTML file.

The original source ZIP also contains standalone reference portraits and inspection previews. Those auxiliary binary copies are not included in this import; the game itself does not depend on them. The site-plan screenshot can be generated by running `test_logic.py` with Playwright and Chromium at `/usr/bin/chromium`.

This is an unofficial campus-life game prototype; reference imagery is not an assertion of endorsement or redistribution rights.
