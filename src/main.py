import typer
import time
import shutil
from prompt_toolkit import PromptSession, print_formatted_text
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.formatted_text import HTML
from prompt_toolkit.output import create_output

app = typer.Typer(no_args_is_help=True)


class SlashCommandCompleter(Completer):
    """Custom completer for slash commands."""
    
    def __init__(self):
        self.commands = {
            '/help': 'Show available commands',
            '/exit': 'Exit the REPL'
        }
    
    def get_completions(self, document, complete_event):
        text = document.text_before_cursor
        
        # Only show completions if the line starts with /
        if text.startswith('/'):
            for cmd, description in self.commands.items():
                if cmd.startswith(text):
                    yield Completion(
                        cmd,
                        start_position=-len(text),
                        display_meta=description
                    )


@app.callback(invoke_without_command=True)
def callback():
    """Termi CLI application."""
    pass


@app.command()
def run():
    """Run the termi application."""
    # Enter alternate screen buffer and clear the terminal
    output = create_output()
    output.enter_alternate_screen()
    output.erase_screen()
    output.flush()
    
    try:
        print_formatted_text(HTML("<ansigreen><b>Welcome to termi REPL! Press Ctrl+D or type /exit to leave.</b></ansigreen>"))
        print_formatted_text(HTML("<gray>Type '/' to see available commands.</gray>"))
        
        completer = SlashCommandCompleter()
        start_time = time.time()
        
        def get_bottom_toolbar():
            elapsed = int(time.time() - start_time)
            left_text = f"Ready ({elapsed} seconds)"
            right_text = "termi v0.1.0"
            
            # Get terminal width and calculate padding for right alignment
            try:
                terminal_width = shutil.get_terminal_size().columns
            except:
                terminal_width = 80  # fallback to default width
            
            # Calculate padding needed to right-align the right text
            padding = terminal_width - len(left_text) - len(right_text)
            if padding < 1:
                padding = 1
            
            return HTML(f'<style bg="ansibrightblack">{left_text}' + ' ' * padding + f'{right_text}</style>')
        
        # Create a PromptSession for efficient repeated prompting
        session = PromptSession(
            message=HTML('<cyan>termi</cyan>> '),
            completer=completer,
            complete_while_typing=True,
            bottom_toolbar=get_bottom_toolbar,
            refresh_interval=1.0,
            reserve_space_for_menu=0,
            output=output
        )
        
        while True:
            try:
                user_input = session.prompt().strip()
                
                if user_input == '/exit':
                    print_formatted_text(HTML("<ansiyellow><b>Goodbye!</b></ansiyellow>"))
                    break
                
                # Handle slash commands
                if user_input == '/help':
                    print_formatted_text(HTML("\n<ansicyan><b>Available commands:</b></ansicyan>"))
                    print_formatted_text(HTML("  <ansiwhite>/help</ansiwhite> <gray>- Show this help message</gray>"))
                    print_formatted_text(HTML("  <ansiwhite>/exit</ansiwhite> <gray>- Exit the REPL</gray>"))
                    print_formatted_text()
                elif user_input.startswith('/') and user_input not in ['/help', '/exit']:
                    print_formatted_text(HTML(f"<ansired><b>Unknown command: {user_input}. Type '/help' for available commands.</b></ansired>"))
                elif user_input:
                    # Echo the input for now - placeholder for future functionality
                    print_formatted_text(HTML(f"<gray>You entered: {user_input}</gray>"))
            
            except EOFError:
                # Handle Ctrl+D
                print_formatted_text(HTML("\n<ansiyellow><b>Goodbye!</b></ansiyellow>"))
                break
            except KeyboardInterrupt:
                # Handle Ctrl+C
                print_formatted_text(HTML("\n<ansiyellow><b>Goodbye!</b></ansiyellow>"))
                break
    finally:
        # Restore the terminal when exiting
        output.quit_alternate_screen()


def main():
    app()


if __name__ == "__main__":
    main()
