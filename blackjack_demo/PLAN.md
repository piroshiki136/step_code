# Blackjack Demo TODO

## 1. Project Setup
- [x] Create directories (`blackjack/`, `assets/`, `tests/`, `scripts/`)
- [x] Wire entrypoint (`main.py`) to start pygame game loop
- [x] Update README with setup and controls

## 2. Domain Logic
- [x] Implement `Card`, `Hand`, `Deck`
- [x] Implement hand scoring with Ace adjustment (1/11)
- [x] Implement blackjack / bust / compare logic

## 3. Game Flow
- [x] Implement `GameState` (`PLAYER_TURN`, `DEALER_TURN`, `ROUND_END`)
- [x] Deal opening cards and resolve natural blackjack
- [x] Implement player actions (`Hit`, `Stand`)
- [x] Implement dealer turn with S17 rule
- [x] Implement round-end and next-round transitions

## 4. UI and Input
- [x] Implement 1280x720 table UI
- [x] Render dealer/player hands and totals
- [x] Implement buttons (`Hit`, `Stand`, `Next Round`, `Restart`)
- [x] Implement key controls (`H`, `S`, `N`, `R`, `ESC`)

## 5. Assets
- [x] Add card images under `assets/cards/`
- [x] Implement image loader and in-memory cache
- [x] Add fallback rendering when image files are missing
- [x] Add `assets/CREDITS.md`

## 6. Tests
- [x] Add scoring tests (Ace edge cases)
- [x] Add blackjack detection tests
- [x] Add dealer S17 behavior test
- [x] Add hand comparison tests
- [x] Add game state transition tests

## 7. Validation
- [x] Run unit tests
- [x] Run app (`uv run python main.py`) (headless init smoke: `SDL_VIDEODRIVER=dummy`)
- [x] Mark completed items and leave remaining tasks explicit

## 8. Localization (Japanese)
- [x] Translate in-game status/result messages to Japanese
- [x] Translate UI labels/buttons/score text to Japanese
- [x] Validate tests still pass after localization changes

## 9. Documentation Localization
- [x] Translate `README.md` to Japanese

## 10. Asset Credit Localization
- [x] Add Japanese text to `assets/CREDITS.md`

## 11. Japanese Font Rendering Fix
- [x] Add Japanese-capable font fallback in `blackjack/ui.py`
- [x] Validate tests still pass after font fallback changes

## 12. UI Layout Fix
- [x] Resolve overlap between score text and dealer label
- [x] Validate tests still pass after layout changes

## 13. Start/End Screen Flow
- [x] Add start screen and end screen in `blackjack/ui.py`
- [x] Replace in-game restart with end-game action
- [x] Implement `スタート画面へ` and `もう一度` actions on end screen
- [x] Update README controls to match new flow
- [x] Validate tests still pass after UI flow changes
