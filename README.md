```text
                     .───. .─. .─. .───.  .─.  .─.          .──.  .─. .─.      
                    ( .─._)│  ╲│ │╱ .─. ) │ │╱╲│ ││╲    ╱│ ╱ ╱╲ ╲ │  ╲│ │      
                   (_) ╲   │   │ ││ │ │(_)│ ╱  ╲ ││(╲  ╱ │╱ ╱__╲ ╲│   │ │      
                   _  ╲ ╲  │ │╲  ││ │ │ │ │  ╱╲  │(_)╲╱  ││  __  ││ │╲  │      
                  ( `─'  ) │ │ │)│╲ `─' ╱ │(╱  ╲ ││ ╲  ╱ ││ │  │)││ │ │)│      
                   `────'  ╱(  (_) )───'  (_)   ╲││ │╲╱│ ││_│  (_)╱(  (_)      
                          (__)    (_)             '─'  '─'       (__)          
                           ,───.  ,─.  _______ ,'│"╲    .───.  .─.  .─..─. .─. 
                  │╲    ╱│ │ .─'  │ │ │__   __││ │╲ ╲  ╱ .─. ) │ │╱╲│ ││  ╲│ │ 
                  │(╲  ╱ │ │ `─.  │ │   )│ │   │ │ ╲ ╲ │ │ │(_)│ ╱  ╲ ││   │ │ 
                  (_)╲╱  │ │ .─'  │ │  (_) │   │ │  ╲ ╲│ │ │ │ │  ╱╲  ││ │╲  │ 
                  │ ╲  ╱ │ │  `──.│ `──. │ │   ╱(│`─' ╱╲ `─' ╱ │(╱  ╲ ││ │ │)│ 
                  │ │╲╱│ │ ╱( __.'│( __.'`─'  (__)`──'  )───'  (_)   ╲│╱(  (_) 
                  '─'  '─'(__)    (_)                  (_)            (__)     
```


# Snowman Meltdown 🔥⛄
 
A terminal-based hangman-style word guessing game — but instead of a man on
a gallows, you're melting a snowman one wrong guess at a time.
 

## How it works
 
- The game starts with an ASCII intro screen before play begins.
- A random secret word is chosen and displayed as blanks.
- Guess one letter at a time.
- Wrong guesses melt the snowman a bit more, shown as ASCII art stages.
- Win by guessing all letters before the snowman fully melts.
- After each round, you're asked if you want to play again.


## Please note

Please note that your terminal should be at least 83 characters wide for the intro to display correctly.


## Run it
 
```bash
python game_logic.py
```
 

## Project structure

- `snowman.py` — main entry point. Start into and game.
- `intro.py` — terminal ascii art animation
- `game_logic.py` — game loop and core logic
- `ascii_art.py` — snowman stages as ASCII art
- `game_config.py` — constants: secret words, prompts, messages
- `helpers.py` — terminal rendering helpers and a/b choice input


## Requirements 

- Python 3.10+
- No external dependencies
 

## Notes

Built with ❤️ and without AI code generation or autocomplete (aside from IntelliSense).<sup>*</sup>

<sup>*</sup> ... except a draft of this readme.