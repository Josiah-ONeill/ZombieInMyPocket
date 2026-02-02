from src.common import InputOptions

from src.model.encounters import CowerEncounter

from ..state import State, StateNames, Triggers, ServiceNames, ServiceMethods


class GetCowerEncounter(State):
    def __init__(self, name=StateNames.GET_COWER_ENCOUNTER):
        super().__init__(name)

    def enter(self):
        self.trigger = Triggers.RUN_ENCOUNTER
        self.needs_input = True
        self.get_user_selection()

    @staticmethod
    def _get_cower_encounter():
        return CowerEncounter()

    def get_user_selection(self):
        self.use_service(
            ServiceNames.CONTROLLER,
            ServiceMethods.GET_INPUT,
            prompt=f"would you like to cower?",
            options=[InputOptions.NO, InputOptions.YES],
            callback=self.get_request_handler()
        )

    @staticmethod
    def get_prompt():
        return "Would you like to cower"

    def handle_request(self, selected_option):
        print(selected_option)
        if selected_option == str(InputOptions.YES.value):
            print("starting cower encounter")
            self.result = (
                self._get_cower_encounter(),
                Triggers.COWER_ENCOUNTER_END
            )
            self.trigger = Triggers.RUN_ENCOUNTER
        else:
            print("cower encounter skipped")
            self.result = None
            self.trigger = Triggers.COWER_ENCOUNTER_END
        self.exit()

    def exit(self):
        super().exit()
