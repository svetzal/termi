✓ OK, first step is our first typer command, which is going to be `run`. The entry point will remain the main.py module.

✓ We're going to need a command name - let's call it `termi` - ensure the pyproject has a command registered for it, and that it calls our main module to execute.

✓ When we run `termi run` we should be dropped into a REPL.

✓ Now I want to make the terminal richer. I want the prompt to be a different colour than the user's typing, for example.

OK now for something hard. I want to implement a series of commands that start with "/" at the user input. When the user presses "/" they should see a list of commands available, for now just "/help" and "/exit". They should be able to keep typing the command or cursor down to select it.

Looks like a good move to adopt prompt-toolkit. Does it deprecate any of our other libraries? If so, we should just remove them and shift to using the prompt_toolkit equivalents of their features.