from itertools import cycle

from textual import events, work
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import (
    Button,
    Footer,
    Header,
    Input,
    Label,
    OptionList,
    RichLog,
    SelectionList,
    Static,
)
from textual.widgets.option_list import Option
from textual.widgets.selection_list import Selection


class StartingScreen(Screen):
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("j", "down", "Down"),
        ("k", "up", "Up"),
    ]

    def __init__(self):
        super().__init__()
        self.selection_list = SelectionList[int]()
        self.x = 0
        self.input = False  # when you make a button set this flag to true so that you create a new button

    def on_mount(self) -> None:
        self.selection_list.focus()

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Welcome to TodoListHypr!")
        # if statement here to not populate until it needs to be
        self.populate_selection_list()
        with Horizontal(id="buttons"):
            yield Button("New Todo", id="NewTodoButton")
            yield Button("Clear", id="ClearButton")
        yield RichLog()

    def populate_selection_list(self):
        with open("/home/archslayer/whatthefuck.txt", "r") as file:
            for line in file:
                self.selection_list.add_option(Selection(line.strip(), self.x, False))
                self.x += 1
            if self.x == 0:
                self.selection_list.add_option(Selection("No Todos", self.x, False))
                self.x += 1

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """I think that it will be better to migrate to a selection list"""

        if event.button.id == "NewTodoButton" and not self.input:
            self.input = True
            self.mount(
                Input(
                    placeholder="What do to do?",
                    classes="input",
                )
            )
            # self.focus(Input)

        # TODO Fix this:
        elif event.button.id == "ClearButton":
            """iterate throught the list and clear the options that are selected"""
            for option in self.selection_list.selected:
                if not option.selected:
                    self.selection_list.add_option(
                        Selection(event.value, self.x, False)
                    )
                if option.selected:
                    continue

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Need to do a list add for the submission of an input"""
        # TODO: Write to a file and figure out haow to save it
        self.selection_list.add_option(Selection(event.value, self.x, False))
        self.x += 1
        event.input.clear()
        return

    # def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
    #     self.option_list.remove_option(event.option_id)


class TodoApp(App):
    BINDINGS = [
        ("q", "quit", "Quit"),
    ]

    def on_mount(self) -> None:
        self.push_screen(StartingScreen())


def main():
    app = TodoApp()
    app.run()


main()
