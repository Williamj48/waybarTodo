from itertools import cycle

from textual import events, work
from textual.app import App, ComposeResult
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
        self.selection_list = SelectionList[str]()
        self.x = 0

    def on_mount(self) -> None:
        self.selection_list.focus()

    def compose(self) -> ComposeResult:
        yield Header()
        yield Label("Welcome to TodoListHypr!")
        # if statement here to not populate until it needs to be
        yield self.selection_list
        yield Button("New Todo", classes="button")
        yield RichLog()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """I think that it will be better to migrate to a selection list"""

        self.mount(
            Input(
                placeholder="What do to do?",
                classes="input",
            )
        )

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Need to do a list add for the submission of an input"""
        # self.query_one("Input").remove() # Will remove the box after add a value
        # self.mount(Label(event.value))
        # self.option_list.add_option(Option(event.value, id=self.x))
        """You needed the option object, because it """
        self.selectionList.add_option(event.value, self.x)
        self.x += 1

        return

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        self.option_list.remove_option(event.option_id)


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
